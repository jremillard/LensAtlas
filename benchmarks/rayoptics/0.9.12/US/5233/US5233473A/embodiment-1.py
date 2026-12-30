"""Rigid endoscope, objective and five relay lenses, field 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.0298, 1.1706e-07, 1.481e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2568, 1.51633),  # 1
    (0.0, 0.1712, None),
    (0.0, 0.1712, 1.788),
    (1.517, 0.2568, None),
    (0.0, 0.6218, 1.788),  # 5
    (0.0, 2.2464, 1.788),
    (318.5083, 0.2568, None),
    (2.6974, 1.661, 1.64),
    (-1.4555, 0.4281, 1.84666),
    (-2.1319, 0.0856, None),  # 10
    (5.6192, 0.4281, 1.72825),
    (2.4376, 1.7038, 1.7725),
    (5.8926, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (0.0, 1.4469, None),  # 15
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (0.0, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),  # 20
    (9.7389, 20.5479, 1.62004),
    (0.0, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),  # 25
    (0.0, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (0.0, 1.4469, None),
    (13.2329, 2.2688, 1.6516),  # 30
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (0.0, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),  # 35
    (0.0, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (0.0, 20.5479, 1.62004),  # 40
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (0.0, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),  # 45
    (-6.6781, 2.4058, None),
    (0.0, 18.5616, 1.62004),
    (0.0, 1.8579, 1.51633),
    (-21.6036, 1.705722, None),  # 49
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
