"""Miniature camera lens, 7 elements, 4.09 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.91, -0.046168, 0.018024, -0.10344, 0.24222, -0.39202, 0.39199, -0.22759, 0.070602, -0.0090891),
    2: (-7.9886, 0.036539, -0.27933, 0.39169, -0.3676, 0.32052, -0.22394, 0.096608, -0.021283, 0.0016825),
    3: (-1.3847, -0.089458, 0.019309, -0.072209, 0.27414, -0.31397, 0.20295, -0.092847, 0.02971, -0.0046057),
    4: (99.0, -0.096279, 0.20207, -0.40077, 0.55805, -0.44455, 0.17978, -0.023048, -0.0031382, 5.6909e-05),
    5: (3.0126, -0.1256, 0.21811, -0.44838, 0.74715, -0.77012, 0.46044, -0.15476, 0.029638, -0.0037639),
    6: (-0.004, -0.030435, 0.035316, -0.045945, 0.24644, -0.71155, 1.2193, -1.2171, 0.65182, -0.14344),
    7: (-99.0, -0.056803, 0.065976, -0.27165, 0.38263, -0.039366, -0.74284, 1.1684, -0.75859, 0.18879),
    8: (-99.0, -0.19005, 0.33524, -1.108, 2.8446, -5.1424, 5.6319, -3.5065, 1.1367, -0.14756),
    9: (99.0, -0.25361, 0.45207, -1.6594, 4.9412, -9.1864, 10.078, -6.4178, 2.2132, -0.32379),
    10: (55.1789, -0.14686, -0.03787, -0.087226, 0.75466, -1.4122, 1.2997, -0.65853, 0.17639, -0.01953),
    11: (9.9915, -0.27526, 0.16146, 0.036704, -0.095536, 0.04259, -0.0060208, 0.0, 0.0, 0.0),
    12: (-6.6261, 0.12133, -0.23752, 0.088297, 0.039345, -0.03844, 0.011556, -0.0015504, 7.1095e-05, 1.379e-06),
    13: (-1.4185, -0.086217, -0.19336, 0.25886, -0.13232, 0.037655, -0.0064998, 0.00067801, -3.9303e-05, 9.6765e-07),
    14: (-6.4455, -0.21139, 0.14779, -0.071994, 0.026006, -0.0071171, 0.0014036, -0.00018425, 1.4184e-05, -4.778e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.93, 0.3, 1.54),  # 1
    (1.59, 0.0493, None),
    (1.5535, 0.8392, 1.55),
    (-58.0862, 0.03, None),
    (5.0853, 0.3, 1.67),  # 5
    (2.5902, 0.316, None),
    (-39144.5613, 0.3434, 1.55),
    (99.6026, 0.0861, None),
    (20.9056, 0.3386, 1.67),
    (12.5612, 0.2067, None),  # 10
    (8.7234, 0.5996, 1.55),
    (-1.7285, 0.3055, None),
    (-3.0414, 0.3, 1.54),
    (1.7795, 0.6041, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.1626, None),  # 16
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
