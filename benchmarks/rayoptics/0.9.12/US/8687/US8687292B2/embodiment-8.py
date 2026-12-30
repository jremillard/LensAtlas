"""Miniature camera lens, 6 elements, 3.39 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.044038, -0.12905, 0.29857, -0.51595, 0.35499, -0.10179, 0.0, 0.0),
    2: (-7.8141, -0.11984, 0.90811, -1.8798, 1.7643, -0.66164, 0.0, 0.0),
    3: (-3.3795, -0.15587, 0.84778, -1.5275, 1.3745, -0.40218, 0.0, 0.0),
    4: (-1.0, -0.069591, -0.058127, 0.10845, 0.18344, -0.51178, 0.47318, 0.0),
    6: (-1.0, -0.22264, -0.02684, -0.14853, 0.12817, 0.16134, -0.11844, 0.0),
    7: (-7.6897, -0.29389, -0.029731, -0.080225, 0.21444, -0.096216, 0.01347, 0.0),
    8: (-3.4056, -0.35926, 0.098381, 0.48811, -0.70095, 0.51312, -0.14732, 0.0),
    9: (0.018392, -0.26585, 0.30181, -0.0031396, -0.11924, 0.053016, 0.006863, 0.0),
    10: (-15.1, 0.076862, -0.15997, 0.090526, -0.032593, -0.0009975, 0.0024837, -9.6081e-05),
    11: (2.1574, 0.22322, -0.36728, 0.30769, -0.17255, 0.060487, -0.011517, 0.00087603),
    12: (-11.532, -0.18406, 0.033614, 0.018599, -0.010054, 0.0022845, -0.00023372, -9.4301e-06),
    13: (-3.294, -0.16246, 0.092535, -0.042289, 0.012991, -0.0024528, 0.00025544, -1.1294e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.166, 0.153, 1.64),  # 1
    (1.575, 0.045, None),
    (1.473, 0.538, 1.544),
    (-100.0, -0.001, None),
    (0.0, 0.416, None),  # 5
    (-6.478, 0.4, 1.544),
    (-3.922, 0.275, None),
    (-1.007, 0.25, 1.65),
    (-1.775, 0.03, None),
    (1.814, 0.507, 1.544),  # 10
    (12.906, 0.316, None),
    (2.617, 0.793, 1.53),
    (1.341, 0.45, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.282, None),  # 15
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
print(json.dumps(out))
