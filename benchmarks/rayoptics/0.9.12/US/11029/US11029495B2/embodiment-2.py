"""Miniature camera lens, 5 elements, 7.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0409, 0.00066171, -0.013191, 0.040959, -0.077354, 0.090501, -0.066421, 0.029889, -0.0075395, 0.00082176),
    2: (-87.776, -0.036705, 0.12844, -0.21753, 0.28999, -0.28373, 0.19128, -0.082735, 0.020471, -0.0021775),
    3: (21.3167, -0.088908, 0.17339, -0.17933, 0.076863, 0.11285, -0.24429, 0.20484, -0.08516, 0.014376),
    4: (0.6433, -0.065448, 0.21783, -0.55997, 1.7314, -3.7716, 5.3596, -4.7019, 2.3069, -0.48379),
    5: (29.9566, 0.0014436, -0.0020642, 0.2391, -0.70846, 1.2303, -1.3252, 0.85873, -0.30572, 0.045641),
    6: (7.0259, 0.012345, 0.065135, -0.19712, 0.56888, -1.0678, 1.2509, -0.88995, 0.3505, -0.058637),
    7: (-61.8388, -0.011946, -0.032025, 0.032834, -0.03137, 0.019821, -0.0080807, 0.0019573, -0.00023899, 1.0458e-05),
    8: (-1.7109, 0.023045, -0.083552, 0.081373, -0.048232, 0.018161, -0.0044688, 0.00069131, -5.892e-05, 2.0142e-06),
    9: (-0.04, -0.021712, -0.019177, 0.051266, -0.035091, 0.012697, -0.0027202, 0.00034693, -2.4375e-05, 7.264e-07),
    10: (26.7262, -0.068065, 0.051696, -0.024561, 0.007477, -0.0014506, 0.000159, -6.3768e-06, -3.6895e-07, 3.359e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8714, 0.9694, 1.55),  # 1
    (-40.0058, 0.1198, None),
    (6.6828, 0.4, 1.67),
    (2.3452, 0.4809, None),
    (9.3343, 0.4, 1.55),  # 5
    (4.026, 1.6352, None),
    (-11.3789, 0.799, 1.65),
    (-3.7108, 0.0699, None),
    (-2.8149, 0.4, 1.54),
    (-16.7246, 0.7957, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.4992, None),  # 12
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
