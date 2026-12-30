"""Miniature camera lens, 6 elements, 3.58 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.20334, 0.015, 0.014281, 0.031077, -0.050221, 0.054398, 0.0, 0.0),
    3: (-1.0, -0.053975, 0.33101, -0.5186, 0.39897, -0.075482, 0.0, 0.0),
    4: (-22.046, -0.015515, 0.018953, -0.045852, -0.045622, 0.031751, 0.0, 0.0),
    5: (-6.9688, 0.031792, -0.041135, 0.021767, -0.043091, 0.0080083, 0.011446, 0.0),
    6: (-30.0, -0.053692, 0.022256, -0.030672, -0.033724, 0.059099, -0.015546, 0.0),
    7: (-30.0, -0.14866, -0.083818, 0.054273, 0.081333, -0.084371, 0.021378, 0.0),
    8: (-6.0624, -0.070575, -0.29435, 0.75303, -0.64391, 0.26898, -0.048264, 0.0),
    9: (-0.81683, -0.057849, 0.010028, 0.22709, -0.23198, 0.10079, -0.016498, 0.0),
    10: (-8.9349, 0.078826, -0.19025, 0.092275, -0.030406, -0.0009285, 0.0023757, 0.0),
    11: (1.3753, 0.17557, -0.38131, 0.30878, -0.17157, 0.060698, -0.011501, 0.00086055),
    12: (-24.026, -0.19002, 0.035324, 0.018523, -0.010336, 0.0022036, -0.00023069, 9.7129e-06),
    13: (-4.6029, -0.18222, 0.097623, -0.042574, 0.012934, -0.0024524, 0.00025592, -1.1161e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.151, None),  # 1
    (2.327, 0.369, 1.566),
    (-94.148, 0.1, None),
    (1.97, 0.24, 1.607),
    (1.265, 0.331, None),  # 5
    (7.607, 0.747, 1.535),
    (-3.293, 0.194, None),
    (-0.959, 0.25, 1.64),
    (-1.779, 0.05, None),
    (1.19, 0.3, 1.535),  # 10
    (3.676, 0.684, None),
    (2.487, 0.335, 1.535),
    (1.24, 0.492, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.308, None),  # 15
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
