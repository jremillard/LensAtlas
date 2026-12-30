"""Miniature camera lens, 6 elements, 4.65 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.74883, -0.0076043, -0.042764, 0.082476, -0.10835, 0.065428, -0.018843, 0.0),
    3: (30.133, -0.11992, 0.17665, -0.15677, 0.064553, -0.010434, -0.00050582, 0.0),
    4: (-49.139, -0.16985, 0.34129, -0.36239, 0.24043, -0.083989, 0.01412, 0.0),
    5: (-21.14, -0.02302, 0.073561, 0.081105, -0.2219, 0.18443, -0.044335, 0.0),
    7: (-48.575, -0.10018, -0.15041, 0.38128, -0.62876, 0.47029, -0.12454, 0.0020256),
    8: (-14.38, -0.078898, -0.091974, 0.22695, -0.31258, 0.21392, -0.061652, 0.0054115),
    9: (-1.2629, -0.064678, 0.10926, -0.038361, 0.0054138, -0.0008086, -5.2827e-05, 0.0),
    10: (-1.3152, -0.059894, 0.11548, -0.14913, 0.13086, -0.058138, 0.011964, -0.00087752),
    11: (-4.79e-08, 0.068754, -0.088793, 0.028387, -0.0030636, -2.329e-05, 1.5446e-05, 0.0),
    12: (-15.351, -0.0016286, -0.032805, 0.0041752, 0.0033864, -0.0011517, 0.00013696, -5.8368e-06),
    13: (-47.196, -0.045073, -0.015598, 0.011917, -0.0025235, 0.00023896, -9.2464e-06, 5.4335e-08),
    14: (-11.097, -0.013584, -0.0058947, 0.003406, -0.00077376, 8.962e-05, -5.2968e-06, 1.2661e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.437, None),  # 1
    (1.792, 0.734, 1.544),
    (14.006, 0.063, None),
    (14.22, 0.24, 1.65),
    (4.293, 0.196, None),  # 5
    (0.0, 0.38, None),
    (10.936, 0.278, 1.583),
    (26.376, 0.355, None),
    (-1.899, 0.484, 1.544),
    (-1.467, 0.1, None),  # 10
    (-22.423, 0.361, 1.583),
    (6.037, 0.1, None),
    (3.335, 1.343, 1.535),
    (2.298, 0.6, None),
    (0.0, 0.145, 1.517),  # 15
    (0.0, 0.36, None),  # 16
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
