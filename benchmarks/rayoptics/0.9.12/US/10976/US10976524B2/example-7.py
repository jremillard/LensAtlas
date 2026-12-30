"""Wide-angle lens, 5 elements, 1.64 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.1102, 0.66781, -1.0012, 1.3634, -1.1531, 0.50032, -0.09418, 0.0),
    3: (-90.0, 2.6042, -10.859, 48.204, -132.83, 216.22, -151.81, 0.0),
    5: (1.1779, -0.19425, 3.795, -52.477, 346.52, -1156.1, 1502.5, 0.0),
    6: (-1.567, -0.93166, 3.269, -9.4016, 13.593, -9.5222, -0.50493, 0.0),
    7: (-89.569, -0.65379, 1.1033, -1.023, -1.084, 2.2128, -1.2595, 0.0),
    8: (-5.6271, -0.44725, 0.88861, -0.98644, 0.35156, 0.22838, -0.17436, 0.0),
    9: (-99.441, 0.11904, -0.18875, 0.26127, -0.27459, 0.13111, -0.023779, 0.0),
    10: (-1.383, 0.53867, -1.1232, 1.5819, -1.4853, 0.88893, -0.30306, 0.045257),
    11: (-28.863, 0.025813, -0.42668, 0.56198, -0.44946, 0.20182, -0.04445, 0.0037015),
    12: (-4.7617, -0.13149, 0.035653, 0.0073716, -0.013795, 0.0059394, -0.0011942, 9.5992e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-20.0, 0.27, 1.54),
    (1.742, 0.57, None),
    (0.0, -0.022, None),
    (2.787, 0.742, 1.54),  # 5
    (-1.289, 0.083, None),
    (2.446, 0.25, 1.66),
    (1.483, 0.209, None),
    (-10.397, 1.008, 1.54),
    (-0.7, 0.104, None),  # 10
    (1.487, 0.32, 1.66),
    (0.568, 0.4, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.425, None),  # 14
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
