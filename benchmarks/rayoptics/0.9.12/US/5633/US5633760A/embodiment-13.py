"""Zoom lens, 7 elements, 28.381 to 54.878 mm, f/4 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (10.7184, 6.765201),
    2: (6.0346, 19.198598),
    3: (3.0198, 34.673216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-100.0, 7.634e-05, -5.937e-07, -7.162e-09, 1.393e-10),
    2: (8.927, 0.0001441, -1.408e-08, -2.213e-08, -1.571e-10),
    11: (-6.38, 4.378e-05, 2.181e-07, 7.409e-10, 2.559e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-375.6894, 1.3814, 1.7424),  # 1
        (20.677, 0.7535, None),
        (41.0394, 2.5116, 1.7552),
        (-20.6383, 0.3139, None),
        (-15.6404, 1.2558, 1.80384),  # 5
        (16.1584, 3.1395, 1.48749),
        (-15.6051, 1.8837, None),
        (99.9455, 3.3907, 1.5186),
        (-10.8218, 1.507, None),
        (0.0, d10, None),  # 10
        (-64.1056, 3.3907, 1.7424),
        (-56.8272, 6.6557, None),
        (-9.7163, 1.2558, 1.62041),
        (-38.7667, d14, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
