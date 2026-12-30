"""Miniature camera lens, 4 elements, 4.905 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    2: (-0.94109623, 0.005731245, 0.008190493, 0.05045809, -0.07770591, 0.07722215, -0.03752852, 0.02061499, -0.02951379, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (98.0, -0.003536015, 0.06331606, -0.0819974, 0.01772343, 0.08029477, -0.1256716, -0.043478, 0.07705004, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (48.411473, 0.01077838, 0.01777966, -0.02489201, 0.08070274, -0.1053885, -0.08130697, 0.09081574, 0.01975718, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (11.606953, 0.03458525, -0.08115762, 0.1560819, -0.100744, -0.02793623, 0.02120832, 0.02855892, 0.0001659272, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (8.9205068, 0.001241932, -0.05299599, 0.02260565, -0.004181199, -0.03525866, 0.007028143, 0.0320788, -0.02783856, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-9.0623054, -0.1701457, 0.001788119, 0.05240836, -0.01109386, -0.008712829, -0.001263356, 0.002999338, 2.245073e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-51.0, -0.2077578, 0.06431488, -0.007554578, 0.007017315, 0.006900898, -0.003130492, -0.001072858, 0.0003502101, 9.699582e-06, 8.296218e-06, 3.324659e-06, 1.142451e-06, -3.669252e-07, -2.854181e-07),
    9: (-7.9019886, -0.09001095, 0.03161898, -0.03542942, 0.03030016, -0.01205459, 0.0006575387, 0.0007762991, -0.0001605671, 1.436834e-06, 7.193818e-07, -1.619363e-07, -4.644676e-08, 4.225989e-08, 2.399317e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.15, None),  # 1
    (1.548, 0.696, 1.51),
    (-10.652, 0.102, None),
    (-15.482, 0.445, 1.614),
    (3.724, 0.877, None),  # 5
    (-3.7, 1.156, 1.534),
    (-1.644, 0.226, None),
    (100.0, 0.586, 1.534),
    (1.716, 0.547, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.442, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
