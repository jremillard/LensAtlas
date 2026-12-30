"""Miniature camera lens, 6 elements, 4.08 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-90.9472, 0.00094506, -3.2852e-05, 7.0288e-07, -9.1808e-09, 7.1883e-11, -3.1158e-13, 5.7654e-16),
    2: (-0.8441, 0.0038066, -0.00021252, 4.2955e-05, -5.636e-06, 3.7487e-07, -8.6589e-09, 1.6045e-11),
    3: (0.9651, 0.0014136, 0.00028679, -9.6595e-05, 3.3498e-05, -6.4579e-06, 7.5206e-07, -4.443e-08),
    4: (-0.5391, 0.011887, 0.0012398, 0.00029969, -0.00020588, 0.00015928, -4.5209e-05, 4.7006e-06),
    5: (25.9744, 0.00055911, 0.0051932, -0.01079, 0.012795, -0.0082466, 0.0027072, -0.00035045),
    6: (-1.4279, -0.004031, 0.0011525, -0.00035377, 9.0504e-05, -9.7804e-06, 1.889e-07, 8.3816e-08),
    7: (0.8259, -0.0043623, 0.00095241, -0.00015486, 1.8924e-05, -1.7454e-06, 1.0931e-07, -3.3404e-09),
    8: (-0.0093, -0.011761, 0.0033769, -0.00051454, 2.8714e-05, 9.0684e-07, -1.6476e-07, 4.9533e-09),
    9: (-2.0868, -0.0078053, 0.002148, -0.00038418, 3.9352e-06, 3.8954e-06, -3.6354e-07, 1.1212e-08),
    10: (-73.2634, -0.0055604, 0.0017178, -0.00031075, 3.0369e-05, -1.6766e-06, 4.9781e-08, -6.1178e-10),
    11: (-0.7297, -0.014559, 0.0013501, -0.00010958, 5.902e-06, -1.9044e-07, 3.3056e-09, -2.3628e-11),
    12: (-0.6597, -0.011035, 0.00092674, -5.8152e-05, 2.1984e-06, -4.902e-08, 5.8159e-10, -2.8287e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.3224, 2.558, 1.54),  # 1
    (4.0336, 3.7542, None),
    (4.4018, 1.5475, 1.65),
    (4.9345, 1.1912, None),
    (11.7877, 2.0504, 1.55),  # 5
    (-7.2568, 0.7715, None),
    (10.4954, 2.6521, 1.51),
    (-4.214, 0.05, None),
    (-4.1262, 0.8, 1.67),
    (-19.5362, 1.2628, None),  # 10
    (4.107, 2.8363, 1.54),
    (4.3959, 0.7945, None),
    (0.0, 0.3, 1.52),
    (0.0, 1.37, None),  # 14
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
