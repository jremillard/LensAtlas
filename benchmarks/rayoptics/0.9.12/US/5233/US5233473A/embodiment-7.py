"""Rigid endoscope, objective and five relay lenses, field 100 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.044  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.023539, -4.1655e-09, 7.2219e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2365, 1.51633),  # 1
    (0.0, 0.1577, None),
    (0.0, 0.1577, 1.788),
    (0.5781, 0.2365, None),
    (0.0, 0.6587, 1.788),  # 5
    (0.0, 3.2828, 1.788),
    (-1.7834, 0.0788, None),
    (3.8305, 1.3953, 1.63854),
    (-1.3401, 0.5518, 1.84666),
    (-2.3263, 0.0202, None),  # 10
    (-3.4179, 0.5518, 1.72825),
    (4.7448, 1.0957, 1.7725),
    (18.8989, 3.1532, None),
    (15.2419, 18.919, 1.62004),
    (0.0, 1.3322, None),  # 15
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (0.0, 18.919, 1.62004),
    (-8.9668, 3.1532, None),  # 20
    (8.9668, 18.919, 1.62004),
    (0.0, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),  # 25
    (0.0, 18.919, 1.62004),
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),
    (0.0, 1.3322, None),
    (12.1839, 2.089, 1.6516),  # 30
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (0.0, 18.919, 1.62004),
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),  # 35
    (0.0, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (0.0, 18.919, 1.62004),  # 40
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),
    (0.0, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),  # 45
    (-6.1487, 2.2151, None),
    (0.0, 17.0902, 1.62004),
    (0.0, 1.7106, 1.51633),
    (-19.891, 1.736627, None),  # 49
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
