"""Miniature camera lens, 6 elements, 3.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (26.063, 0.014507, 0.084809, -0.047091, 0.041835, -0.012355, 0.0, 0.0),
    2: (-1.0, -0.010862, 0.62309, -1.4819, 2.1526, -1.383, 0.0, 0.0),
    4: (-1.6311, -0.17432, 0.57744, -1.869, 2.6862, -2.1822, 0.0, 0.0),
    5: (-43.697, -0.25314, -0.079586, -0.13546, -0.070004, 0.35345, -0.34009, 0.0),
    6: (0.99292, -0.16833, -0.080668, -0.16176, 0.20282, 0.35138, -0.26687, 0.0),
    7: (-1.1636, -0.15193, -0.13498, -0.04964, 0.23882, -0.06524, -0.0061906, 0.0),
    8: (-3.3213, -0.41936, 0.087396, 0.59282, -0.65224, 0.42538, -0.13594, 0.0),
    9: (1.4998, -0.34465, 0.37891, 0.018037, -0.1234, 0.076192, -0.0065596, 0.0),
    10: (-10.931, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (3.0, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-15.756, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-2.4507, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.307, 0.298, 1.544),  # 1
    (-23.788, 0.061, None),
    (0.0, -0.021, None),
    (2.456, 0.4, 1.544),
    (4.733, 0.245, None),  # 5
    (32.143, 0.462, 1.544),
    (-2.938, 0.248, None),
    (-0.793, 0.26, 1.64),
    (-2.097, 0.03, None),
    (1.405, 0.35, 1.535),  # 10
    (4.874, 0.243, None),
    (2.008, 1.11, 1.535),
    (1.73, 0.492, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.426, None),  # 15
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
