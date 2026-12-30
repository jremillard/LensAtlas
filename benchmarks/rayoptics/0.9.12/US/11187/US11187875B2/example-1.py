"""Miniature camera lens, 6 elements, 4.12 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.328, 0.005, 0.005, 0.039, -0.236, 0.434, -0.377, 0.114, 0.0),
    2: (0.979, -0.047, -0.103, 0.42, -0.994, 1.244, -0.78, 0.193, 0.0),
    3: (-0.947, -0.01, -0.059, 0.488, -1.14, 1.402, -0.793, 0.172, 0.0),
    4: (1.0, 0.018, 0.115, -0.33, 0.997, -1.581, 1.199, -0.194, 0.0),
    5: (-1.0, -0.101, 0.322, -2.074, 6.309, -10.659, 9.231, -3.033, 0.0),
    6: (0.0, -0.048, -0.133, 0.589, -1.932, 3.328, -2.982, 1.152, 0.0),
    7: (0.953, -0.104, -0.207, 0.588, -0.573, -0.556, 1.608, -1.287, 0.364),
    8: (13.443, -0.085, -0.293, 0.796, -1.059, 0.762, -0.276, 0.039, 0.0),
    9: (2.121, 0.077, -0.359, 0.431, -0.32, 0.126, -0.021, 0.001, 0.0),
    10: (-14.908, -0.087, 0.011, 0.019, -0.02, 0.008, -0.002, 0.0, 0.0),
    11: (-2.928, -0.412, 0.242, -0.077, 0.01, -0.002, 0.0, 0.0, 0.0),
    12: (-1.005, -0.321, 0.179, -0.076, 0.02, -0.004, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4366, 0.6149, 1.546),  # 1
    (6.0246, 0.0637, None),
    (32.94, 0.23, 1.667),
    (5.5563, 0.2053, None),
    (6.3389, 0.303, 1.546),  # 5
    (11.458, 0.3174, None),
    (188.5888, 0.25, 1.667),
    (13.9623, 0.3471, None),
    (12.9145, 0.6132, 1.656),
    (5.8164, 0.1, None),  # 10
    (1.652, 0.5937, 1.536),
    (1.4482, 0.198, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.7087, None),  # 14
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
