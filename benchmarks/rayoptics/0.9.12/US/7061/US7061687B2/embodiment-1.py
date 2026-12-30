"""Zoom lens, 6 elements, 2.3 to 6.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.12  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (3.501, 0.792, 0.75, 0.35),
    2: (1.713, 0.992, 2.338, 0.35),
    3: (0.867, 1.46, 2.716, 0.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0023522, -0.0019542, 0.00045872, -0.00040448),
    4: (-1.004, 0.0049833, -0.022764, 0.011914, -0.0065788),
    6: (0.89352, -0.024343, -0.011284, 0.0036955, -0.0038957),
    9: (0.0, -0.037955, -0.045301, 0.39854, -0.35193),
    10: (0.0, 0.0040338, -0.068512, 0.50097, -0.32677),
    11: (0.0, -0.0075311, -0.13475, 0.19807, -0.032229),
    12: (0.0, -0.027873, 0.024173, -0.047793, 0.041961),
}  # fmt: skip


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (4.636, 0.5, 1.5168),  # 1
        (1.4, 0.6, None),
        (3.033, 0.5, 1.52996),
        (1.852, d4, None),
        (0.0, 0.17, None),  # 5
        (2.178, 0.97, 1.6935),
        (-1.846, 0.45, 1.7552),
        (-3.157, d8, None),
        (-4.373, 0.5, 1.82114),
        (9.706, 1.22, None),  # 10
        (-3.495, 0.5, 1.52996),
        (-4.623, d12, None),
        (0.0, 0.5, 1.5168),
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
