"""Objective for a stereo endoscope, 2.36 mm, f/2.94, 80 degrees, visible and infrared. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.12  # no value depends on it
DISTANCE = 50.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00511571, -0.0169659, 0.0106248, -0.00487109),
    7: (0.0, 0.028874, 0.00977809, -0.000142912, 0.00672231),
    15: (0.0, -0.0346977, -0.00408369, -0.000926952, -0.000432918),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.1997, 0.2, 1.8866),  # 1
    (1.5174308112, 0.8234, None),
    (-32.9231, 0.2, 1.5924),
    (3.4946, 0.1549, None),
    (2.1633, 1.2998, 1.81),  # 5
    (5.4413, 1.0259, 2.0017),
    (6.1577003058, 0.4489, None),
    (0.0, 0.0708, None),
    (2.37, 0.2, 1.8506),
    (1.532, 1.6604, 1.5924),  # 10
    (-2.3902, 0.1, None),
    (4.2639, 1.6624, 1.4588),
    (-1.5713, 0.2, 1.7143),
    (38.2137, 1.4227, None),
    (-2.7350888154, 0.383, 1.772),  # 15
    (-3.3581, 0.5, None),
    (0.0, 0.1, 1.4585),
    (0.0, 0.2514, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["m"] = abs(magnification(lens))
out["f"] = None  # this program cannot calculate it
out["bf0"] = None  # this program cannot calculate it
out["h"] = None  # this program cannot calculate it
print(json.dumps(out))
