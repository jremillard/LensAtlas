"""Miniature camera lens, 6 elements, 3.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.9921, 0.0052627, 0.32472, -1.3632, 1.3266, 2.0282, -3.6199),
    3: (-8.2573, -0.081698, -0.15394, 0.39719, -1.2773, 0.66948, -0.34242),
    4: (-19.116, -0.21639, 0.4717, -1.2244, 1.1559, 0.014439, -1.9141),
    5: (-5.7747, -0.26578, 0.38804, -0.31728, 0.084893, -0.27697, 0.11117),
    6: (-2.6741, -0.16983, -0.048016, 0.11718, -0.12437, -0.11046, 0.12588),
    7: (-1.0, -0.012392, -0.18238, 0.038981, 0.0080491, 0.029757, 0.0021626),
    8: (-1.5955, 0.36797, -0.86085, 1.1386, -0.92466, 0.59783, -0.20243),
    9: (-2.4668, 0.12521, -0.27396, 0.33339, -0.24179, 0.12969, -0.032535),
    10: (-30.0, -0.14944, 0.17878, -0.095473, 0.014553, 0.0011462, -0.00045306),
    11: (-5.2769, -0.058222, 0.0019466, 0.10837, -0.085163, 0.025813, -0.0029818),
    12: (-10.907, -0.12983, 0.035852, -0.0059786, 0.00053077, 0.00018975, -4.8984e-05),
    13: (-5.336, -0.08593, 0.025299, -0.0063028, 0.0010548, -0.00013106, 8.7158e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.104, None),  # 1
    (1.933, 0.426, 1.544),
    (4.287, 0.1, None),
    (3.602, 0.234, 1.633),
    (2.278, 0.162, None),  # 5
    (2.206, 0.391, 1.544),
    (31.367, 0.414, None),
    (-0.872, 0.232, 1.633),
    (-1.375, 0.05, None),
    (10.91, 0.687, 1.544),  # 10
    (-0.884, 0.191, None),
    (4.6, 0.276, 1.544),
    (0.757, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.544, None),  # 15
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
