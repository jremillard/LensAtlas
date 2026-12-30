"""Miniature camera lens, 6 elements, 7.231 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.36  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4405, 0.002013, 0.00076376, -0.00095695, 0.0004303, -0.00016739, 4.9417e-05, -1.4508e-05, 2.8493e-06, -2.5258e-07),
    2: (-181.71, 0.039701, -0.043457, 0.035786, -0.021388, 0.0089295, -0.0025198, 0.0004545, -4.7049e-05, 2.1035e-06),
    3: (6.9396, 4.8151e-16, 3.5488e-15, -9.9441e-15, 1.4424e-14, -1.2134e-14, 6.1559e-15, -1.8589e-15, 3.0776e-16, -2.1504e-17),
    4: (-0.46651, -0.068931, 0.10239, -0.091144, 0.051021, -0.0098196, -0.0073454, 0.0056648, -0.0015512, 0.00015854),
    5: (2.9437, 0.0094378, 0.016825, -0.04001, 0.070709, -0.077117, 0.051636, -0.020717, 0.0045579, -0.00041993),
    6: (139.7, -0.01125, -0.004769, 0.022379, -0.045937, 0.055272, -0.040151, 0.017302, -0.00406, 0.00040182),
    7: (300.0, -0.052154, -0.0021967, -0.015599, 0.036143, -0.060983, 0.066414, -0.043568, 0.015738, -0.0023755),
    8: (-16.673, -0.035115, -0.0024208, 0.0078887, -0.021805, 0.034549, -0.030965, 0.016205, -0.0045779, 0.00054329),
    9: (19.36, -0.11791, 0.10945, -0.15171, 0.15354, -0.10613, 0.048057, -0.013488, 0.0021319, -0.00014468),
    10: (-52.509, -0.14844, 0.16473, -0.12198, 0.057128, -0.018549, 0.004327, -0.00069156, 6.6247e-05, -2.7975e-06),
    11: (7.9356, -0.14177, 0.16751, -0.12213, 0.05593, -0.016982, 0.0034417, -0.00044923, 3.414e-05, -1.146e-06),
    12: (-131.62, -0.020986, 0.0091622, -0.0044972, 0.0018504, -0.00054833, 0.00010418, -1.1923e-05, 7.4636e-07, -1.9578e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.394, 1.063, 1.5661),  # 1
    (-7.597, 0.02, None),
    (9.668, 0.245, 1.661),
    (1.858, 0.682, None),
    (4.035, 0.705, 1.5661),  # 5
    (79.161, 0.768, None),
    (54.121, 0.649, 1.67),
    (20.736, 1.262, None),
    (-8.255, 0.318, 1.5444),
    (3.82, 0.046, None),  # 10
    (7.335, 0.9, 1.661),
    (21.67, 0.095, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.613, None),  # 14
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
