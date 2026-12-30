"""Rigid endoscope, objective and five relay lenses, field 110 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.038  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.013138, -1.7962e-08, -2.447e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2265, 1.51633),  # 1
    (0.0, 0.151, None),
    (0.0, 0.151, 1.788),
    (0.3665, 0.2265, None),
    (0.0, 0.2085, 1.788),  # 5
    (0.0, 3.5657, 1.788),
    (-1.7664, 0.0755, None),
    (3.1657, 1.3361, 1.63854),
    (-1.2832, 0.5284, 1.84666),
    (-2.2217, 0.4437, None),  # 10
    (-1.6415, 0.5284, 1.72825),
    (5.6173, 1.0492, 1.7725),
    (-23.3361, 3.0194, None),
    (16.3164, 18.1161, 1.62004),
    (0.0, 1.2757, None),  # 15
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (0.0, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),  # 20
    (8.5863, 18.1161, 1.62004),
    (0.0, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),  # 25
    (0.0, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),
    (0.0, 1.2757, None),
    (11.6668, 2.0003, 1.6516),  # 30
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (0.0, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),  # 35
    (0.0, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (0.0, 18.1161, 1.62004),  # 40
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),
    (0.0, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),  # 45
    (-5.8877, 2.1211, None),
    (0.0, 16.3649, 1.62004),
    (0.0, 1.638, 1.51633),
    (-19.0469, 1.681713, None),  # 49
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
