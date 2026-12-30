"""Miniature camera lens, 7 elements, 4.256 mm, f/1.610. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.0875, 0.0043, 0.0051, -0.0107, 0.0157, -0.0116, 0.0042, -0.0006, 0.0),
    2: (25.239, -0.0649, 0.2073, -0.4137, 0.472, -0.3196, 0.119, -0.019, 0.0),
    3: (-1.7461, -0.1041, 0.3118, -0.5508, 0.6169, -0.4129, 0.1566, -0.0264, 0.0),
    4: (-0.0238, -0.0685, 0.11, -0.0081, -0.2137, 0.4018, -0.2921, 0.0875, 0.0),
    5: (0.8405, -0.0823, 0.0538, -0.0046, -0.0765, 0.1601, -0.1299, 0.0421, 0.0),
    6: (6.608, -0.1086, 0.0588, -0.0507, 0.048, -0.0168, 0.001, 0.0003, 0.0),
    7: (21.918, -0.0385, -0.0011, 0.0112, -0.0177, 0.0301, -0.0163, 0.0027, 0.0),
    8: (25.736, -0.0248, -0.0082, -0.0047, 0.0083, -0.0029, 0.0004, -2e-05, 0.0),
    9: (1.6857, -0.0267, 0.0322, -0.1034, 0.0865, -0.0378, 0.0096, -0.0012, 0.0),
    10: (69.409, -0.0298, 0.003, -0.0334, 0.0256, -0.0076, 0.001, -5e-05, 0.0),
    11: (-52.836, 0.0057, -0.0573, 0.0402, -0.0183, 0.0046, -0.0006, 3e-05, 0.0),
    12: (-34.09, -0.0239, -0.0095, 0.0073, -0.0028, 0.0006, -6e-05, 3e-06, 0.0),
    13: (-0.9427, -0.2417, 0.0607, -0.0015, -0.0024, 0.0006, -7e-05, 4e-06, -8e-08),
    14: (-1.0048, -0.2102, 0.0796, -0.0236, 0.0052, -0.0008, 7e-05, -3e-06, 7e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6723, 0.7383, 1.547),  # 1
    (6.857, 0.02, None),
    (2.1918, 0.162, 1.66),
    (1.6162, 0.361, None),
    (4.2114, 0.1981, 1.66),  # 5
    (3.7067, 0.1568, None),
    (13.0598, 0.417, 1.547),
    (-10.8786, 0.3033, None),
    (-7.2645, 0.2508, 1.65),
    (-20.0451, 0.121, None),  # 10
    (6.6528, 0.8628, 1.65),
    (6.2317, 0.1408, None),
    (2.1121, 0.6671, 1.537),
    (1.546, 0.1957, None),
    (0.0, 0.12, None),  # 15
    (0.0, 0.515, None),  # 16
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
