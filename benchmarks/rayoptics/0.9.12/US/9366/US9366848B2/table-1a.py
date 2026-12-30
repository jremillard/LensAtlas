"""Wafer lens of six parts, 2.062 mm f/2.4, 72 degrees, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0401, 0.1107, 1.2978, -12.442, 56.9838, -92.4287, 0.0),
    6: (-9.7415, 0.1749, -0.9057, 13.2694, -56.1152, 82.5919, 0.0),
    7: (-100.4827, -1.4587, 9.7403, -52.2031, 180.5617, -322.0565, 220.9903),
    11: (-3.2628, -0.5035, 0.619, -1.5338, 5.3121, -4.2196, 0.0),
    12: (-45.3328, -0.4151, -0.8226, 2.5778, -2.2566, 0.5994, 0.0),
    16: (-4.2694, -0.4152, 0.3979, -0.2988, 0.1338, -0.0291, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.015, 0.244, 1.511),  # 1
    (0.0, 0.0, None),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.02, 1.595),  # 5
    (5.521, 0.308, None),
    (-1.88, 0.02, 1.595),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.345, 1.52),  # 10
    (-0.715, 0.038, None),
    (1.679, 0.046, 1.52),
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.026, 1.52),  # 15
    (0.597, 0.476, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.04, None),  # 18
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
out["f"] = focal_length(lens)
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
