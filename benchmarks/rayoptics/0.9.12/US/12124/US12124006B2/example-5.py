"""Miniature camera lens, 6 elements, 2.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-74.2415, 0.12512, -0.07499, 0.035399, -0.012032, 0.0028094, -0.00043669, 4.2911e-05, -2.3987e-06, 5.7748e-08),
    2: (-1.0, 0.18974, -0.048046, -0.079711, 0.14294, -0.11271, 0.048125, -0.011522, 0.0014633, -7.7097e-05),
    3: (-4.0021, -0.015442, 0.0083513, -0.43456, 1.3439, -2.6402, 3.3485, -2.5001, 0.99575, -0.16409),
    4: (-3.124, 0.012611, -0.21084, 1.1798, -5.4075, 15.927, -29.059, 32.403, -20.109, 5.2927),
    5: (8.7942, 0.011194, -0.058032, 0.39031, -1.5392, 3.4335, -4.3925, 2.9103, -0.75572, 0.0),
    6: (6.0962, -0.16363, -0.099889, 0.3896, -0.72639, 0.6808, -0.13599, -0.29581, 0.23336, -0.05004),
    7: (34.5162, -0.21284, -0.17339, 0.050566, 0.40602, -1.007, 1.0867, -0.5939, 0.13629, 0.0),
    8: (2.4655, -0.039623, -0.21661, 0.32144, -0.22153, 0.063235, 0.010304, -0.010805, 0.0019989, 0.0),
    9: (77.0936, 0.010603, -0.060782, 0.035363, 0.034181, -0.061975, 0.040473, -0.014235, 0.0026718, -0.00020858),
    10: (-1.4594, 0.16961, -0.24194, 0.21619, -0.1431, 0.070459, -0.023307, 0.0046968, -0.00051546, 2.3674e-05),
    11: (-90.0, -0.085479, -0.021372, 0.018119, 0.0024469, -0.0048657, 0.0016961, -0.00028267, 2.4118e-05, -8.6326e-07),
    12: (-4.9276, -0.071137, 0.027388, -0.0081394, 0.0018765, -0.00032354, 3.8315e-05, -2.8658e-06, 1.2082e-07, -2.1839e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.9809, 0.3969, 1.55),  # 1
    (4.0826, 0.8465, None),
    (2.542, 0.28, 1.62),
    (4.9853, 0.2461, None),
    (4.6734, 0.8557, 1.55),  # 5
    (-4.2393, 0.1672, None),
    (6.6511, 0.28, 1.67),
    (6.7256, 0.3076, None),
    (19.2468, 1.4208, 1.55),
    (-1.0992, 0.03, None),  # 10
    (4.0268, 0.6087, 1.65),
    (0.9012, 0.5701, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.43, None),  # 14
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
