"""Zoom lens, 6 elements, 3.3 to 26.4 mm, f/4.1 to 5.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.16  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.174, 6.626, 2.4, 1.783659),
    2: (4.737, 2.285, 6.741, 1.77736),
    3: (12.361, 0.501, 8.525, 1.772291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 0.0035558, -0.0019282, 0.00058717, -6.9677e-05, 2.4236e-06),
    5: (0.0, -0.010687, -0.001329, -0.0020252, 0.00097516, -0.00017463),
    9: (0.0, -0.0086322, 0.0025268, -0.0043939, 0.0018136, -0.00032438),
    11: (0.0, 0.014049, 0.0015318, -0.00016627, -0.00068691, 0.00030468),
    12: (0.0, 0.030477, 0.011214, -0.0067234, 0.0040279, -0.00039886),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (10.961, 0.6, 1.84666),  # 1
        (7.086, 2.8, 1.58267),
        (-481.533, d3, None),
        (-12.033, 0.5, 1.8042),
        (2.061, 1.05, None),  # 5
        (4.652, 1.2, 1.7985),
        (15.453, d7, None),
        (0.0, 0.4, None),
        (2.093, 1.5, 1.48749),
        (-6.957, 0.1, None),  # 10
        (-35.846, 0.69, 1.84666),
        (7.127, d12, None),
        (0.0, 4.0, 1.5168),
        (0.0, d14, None),  # 14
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
