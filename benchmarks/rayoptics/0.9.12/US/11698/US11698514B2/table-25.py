"""Miniature camera lens, 6 elements, 5.99 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3075, 0.011673, -0.019748, 0.06584, -0.10665, 0.10841, -0.069451, 0.027579, -0.0061194, 0.00053379),
    2: (24.5365, -0.020755, 0.20302, -0.54856, 1.0145, -1.2966, 1.0965, -0.58197, 0.17468, -0.022487),
    3: (-38.67, -0.10692, 0.39744, -0.84057, 1.2415, -1.2748, 0.88021, -0.38706, 0.098573, -0.011127),
    4: (-67.9124, 0.0087, 0.16831, -0.65636, 1.6668, -2.8669, 3.179, -2.1609, 0.8165, -0.13237),
    5: (-16.5784, -0.10211, 0.20479, -1.6168, 7.8901, -26.264, 53.02, -63.817, 42.06, -11.642),
    6: (-68.2916, -0.51157, 2.7447, -10.923, 32.144, -66.327, 90.747, -78.483, 38.857, -8.365),
    7: (-60.9896, -0.41803, 1.816, -6.4824, 18.158, -34.677, 43.248, -34.22, 15.661, -3.1466),
    8: (-13.4734, -0.25653, 0.57565, -1.2022, 2.4843, -3.599, 3.5145, -2.2697, 0.87046, -0.14702),
    9: (0.0, -0.011102, -0.0014686, -0.0057951, -0.017258, 0.072029, -0.074029, 0.034779, -0.0079082, 0.00070952),
    10: (0.0, 0.014203, -0.012835, 0.025347, -0.046291, 0.047611, -0.026929, 0.008478, -0.0014198, 0.0001014),
    11: (1.0399, -0.083692, 0.049367, 0.0072921, -0.023022, 0.012127, -0.0031466, 0.00043671, -2.9222e-05, 6.1494e-07),
    12: (0.0, -0.13203, 0.10462, -0.092461, 0.0705, -0.037857, 0.012963, -0.0026915, 0.00030773, -1.4698e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5571, 1.1413, 1.55),  # 1
    (-10.7741, 0.1126, None),
    (-8.2795, 0.24, 1.67),
    (4.1135, 0.5969, None),
    (-5.7635, 0.2868, 1.67),  # 5
    (-2.6692, 0.0662, None),
    (-4.9761, 0.24, 1.55),
    (4.9408, 0.6234, None),
    (-12.0, 0.3516, 1.55),
    (-10.0, 0.6056, None),  # 10
    (-4.7234, 0.4556, 1.64),
    (-63.7579, 0.0641, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.546, None),  # 14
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
