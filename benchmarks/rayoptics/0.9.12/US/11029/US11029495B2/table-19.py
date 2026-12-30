"""Miniature camera lens, 5 elements, 5.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.1446, -0.0045938, -0.053558, 0.17652, -0.3881, 0.45122, -0.24753, -0.011271, 0.074881, -0.025209),
    2: (-17.4473, -0.023869, 0.49728, -1.7095, 3.4016, -4.2077, 3.0566, -1.0615, 0.0082907, 0.068464),
    3: (16.0155, -0.16972, 0.67731, -1.0039, -2.0835, 13.623, -30.477, 36.298, -22.844, 5.9801),
    4: (0.4795, -0.13305, 1.0361, -6.0354, 40.277, -181.2, 516.82, -889.67, 844.44, -337.59),
    6: (-79.2621, 0.27461, -0.59291, 6.2529, -37.856, 138.86, -314.78, 428.92, -319.46, 99.307),
    7: (-3.1779, 0.27994, 0.61832, -7.031, 44.483, -177.12, 442.0, -671.98, 568.66, -205.15),
    8: (13.9771, -0.05618, 0.33246, -0.87679, 1.2183, -1.0021, 0.49823, -0.14501, 0.022493, -0.001418),
    9: (-13.7149, -0.18317, 0.27156, -0.26247, 0.14684, -0.060258, 0.018995, -0.0030299, -4.8063e-05, 4.734e-05),
    10: (-8.3325, -0.14631, -0.71967, 2.1191, -2.5652, 1.7273, -0.69412, 0.16614, -0.021936, 0.0012333),
    11: (-27.0008, -0.03213, -0.51984, 1.0176, -0.94278, 0.51504, -0.17498, 0.036425, -0.0042599, 0.00021451),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3572, 0.8972, 1.55),  # 1
    (-9.5086, 0.06, None),
    (4.6002, 0.24, 1.67),
    (1.5716, 0.2658, None),
    (0.0, 0.048, None),  # 5
    (-18.5678, 0.24, 1.55),
    (5.168, 1.3046, None),
    (-6.584, 0.573, 1.65),
    (-4.6292, 0.1264, None),
    (-3.7707, 0.33, 1.54),  # 10
    (-24.3125, 0.2619, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3931, None),  # 13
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
