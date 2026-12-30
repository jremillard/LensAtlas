"""Miniature camera lens, 7 elements, 1.49 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.3908, -0.11656, 0.026945, 0.0, 0.0, 0.0),
    2: (-0.8427, -0.016994, 0.20719, 0.0, 0.0, 0.0),
    3: (-10.0, 0.19252, -0.56515, 1.1076, -0.94713, 0.0),
    4: (0.0, -0.75756, 1.3078, -1.2892, 0.41546, 0.0),
    5: (-10.0, -0.34726, 0.18159, -0.49544, 0.2696, 0.0),
    6: (-1.3014, 0.35322, -1.1931, 1.195, 0.25795, 0.0),
    7: (-2.1637, 0.1481, -0.10011, 0.10023, 0.0, 0.0),
    8: (-2.1941, -0.259, 0.36044, -0.33334, 0.0, 0.0),
    10: (-10.0, -0.5402, 0.90739, -0.55813, -1.6026, 0.0),
    11: (-9.3355, 0.15608, -0.55465, 1.939, -1.942, 0.0),
    12: (-6.6567, -0.069973, 1.5873, -5.6185, 10.265, -8.0502),
    13: (0.0, -0.0098203, 1.3031, -2.208, 1.1246, 0.0),
    14: (-3.4437, -0.31644, 0.19389, -0.062521, 0.0084818, 0.0),
    15: (-3.0672, -0.28951, 0.17221, -0.070473, 0.01069, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4296, 0.2, 1.55),  # 1
    (0.568, 0.8212, None),
    (-3.2551, 0.2, 1.67),
    (-302.1691, 0.03, None),
    (1.5932, 0.2142, 1.67),  # 5
    (2.746, 0.03, None),
    (1.0667, 0.7, 1.55),
    (-1.4159, -0.1129, None),
    (0.0, 0.2309, None),
    (4.7336, 0.2, 1.67),  # 10
    (1.0777, 0.0657, None),
    (1.5432, 0.2571, 1.55),
    (13.315, 0.5353, None),
    (0.9909, 0.2278, 1.55),
    (0.9333, 0.4179, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3728, None),  # 17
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
