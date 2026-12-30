"""Zoom lens, 8 elements, 38.8047 to 110.5116 mm, f/4.3 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d11, d15
    1: (1.8467, 5.2744, 18.2712, 10.6744),
    2: (13.8498, 2.1059, 7.2857, 30.9922),
    3: (15.8647, 1.507, 1.8837, 56.2388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -5.2951e-05, 6.256e-07, -2.317e-08, 3.9648e-10),
    12: (0.0, 1.6089e-05, -8.0269e-08, 9.7383e-10, -1.3151e-12),
}  # fmt: skip


def rows(d3, d7, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (26.0869, 3.893, 1.5186),  # 1
        (-77.9184, 1.381, 1.86074),
        (-374.3615, d3, None),
        (-35.9139, 1.256, 1.7481),
        (12.8896, 0.879, None),  # 5
        (14.1455, 1.884, 1.86074),
        (33.2668, d7, None),
        (0.0, 2.512, None),
        (26.2085, 4.019, 1.5186),
        (-8.5578, 1.507, 1.80518),  # 10
        (-13.0283, d11, None),
        (-34.9909, 2.888, 1.80518),
        (-21.7564, 4.019, None),
        (-14.2192, 1.507, 1.77279),
        (-133.1266, d15, None),  # 15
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
