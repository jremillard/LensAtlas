"""Zoom lens, 10 elements, 1 to 24.92 mm, f/1.65 to 2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (0.3108, 11.0279, 2.3605, 2.3195, 0.2999381),
    2: (9.3259, 2.0129, 1.1198, 3.5403, 0.2998894),
    3: (10.4145, 0.9242, 2.7403, 1.9527, 0.2999744),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0013192, -0.00025167, 3.4464e-05, -4.0494e-06),
    14: (0.0, -0.0046104, -3.4146e-05, 0.00016459, -5.2188e-05),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (16.7047, 0.4212, 1.84666),  # 1
        (9.4054, 1.7993, 1.48749),
        (0.0, 0.0818, None),
        (9.8552, 1.2186, 1.7725),
        (34.5954, d5, None),  # 5
        (13.372, 0.2454, 1.834),
        (1.832, 1.1017, None),
        (-4.4982, 0.2658, 1.54814),
        (2.4536, 0.8424, 1.84666),
        (18.5122, d10, None),  # 10
        (0.0, 0.5521, None),
        (4.5868, 0.6543, 1.58313),
        (-40.8929, d13, None),
        (6.2244, 0.5234, 1.58313),
        (-16.3735, 0.6257, 1.84666),  # 15
        (2.7112, 0.9814, 1.72342),
        (-5.3161, d17, None),
        (0.0, 0.9613, 1.5168),
        (0.0, d19, None),  # 19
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
