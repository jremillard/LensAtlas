"""Zoom lens, 17 elements, 18.5399 to 194.9318 mm, f/3.6232 to 6.3201. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d24, d32
    1: (1.5754, 26.7185, 8.438, 43.6322),
    2: (25.316, 11.0456, 1.7552, 77.6909),
    3: (48.3736, 1.8, 1.3513, 97.8393),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.41367e-05, -7.38433e-08, -8.72787e-09, 3.81661e-11),
    9: (0.0, -2.66825e-05, -2.95427e-07, -6.67029e-09, 2.59262e-11),
    21: (0.0, 1.12063e-05, -2.06629e-08, 5.73517e-10, -3.92896e-12),
    25: (0.0, 3.53392e-05, -4.51371e-07, -5.44342e-09, 2.54185e-11),
    26: (0.0, 7.41141e-05, -4.05428e-07, -5.73462e-09, 3.14641e-11),
}  # fmt: skip


def rows(d5, d13, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (80.2915, 1.2, 1.84666),  # 1
        (52.6354, 6.6, 1.497),
        (-1504.208, 0.2, None),
        (48.7703, 4.4, 1.51742),
        (182.8452, d5, None),  # 5
        (127.4384, 1.1, 1.83481),
        (11.4058, 6.45, None),
        (-22.0295, 1.0, 1.535),
        (-166.2313, 0.2, None),
        (64.2442, 4.2, 1.80518),  # 10
        (-21.2244, 0.45, None),
        (-17.4752, 0.7, 1.7725),
        (-155.8897, d13, None),
        (0.0, 0.9, None),
        (32.6419, 3.5, 1.48749),  # 15
        (-28.1506, 1.5924, None),
        (26.4974, 3.2, 1.48749),
        (-109.3432, 0.8, None),
        (-29.9711, 0.8, 1.84666),
        (-85.4292, 2.1097, None),  # 20
        (-48.1844, 0.2, 1.5146),
        (-46.7946, 0.7, 1.834),
        (18.0979, 3.0, 1.80518),
        (301.6141, d24, None),
        (65.5875, 1.2, 1.535),  # 25
        (75.5606, 0.4, None),
        (42.6692, 5.6, 1.5168),
        (-19.3982, 0.2, None),
        (-39.2704, 0.8, 1.90366),
        (29.0278, 0.3, None),  # 30
        (34.187, 4.5, 1.61293),
        (-35.7927, d32, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
