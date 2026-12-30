"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d13, d17
    1: (0.812, 0.153, 0.429, -0.000126404),
    2: (0.708, 0.248, 0.438, -0.001389056),
    3: (0.643, 0.313, 0.438, -0.001765688),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-5.11433, -0.104885, 1.35442, -1.33015, 0.131848, 0.046042, 0.682126, -0.158695, 0.254533, -1.43722, 0.567722, 2.74771, -6.67328, 6.88509, -2.56945),
    2: (-0.8645, -0.0564576, 1.16151, 0.29824, -3.14239, 2.36375, 1.13462, -0.571139, -0.997575, 2.55271, -7.18167, 4.75453, -6.72567, 18.9731, -12.3568),
}  # fmt: skip


def rows(d4, d9, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-1.196, 0.209, 1.491),  # 1
        (-1.398, 0.2, None),
        (-2.629, 0.065, 1.4875),
        (0.968, d4, None),
        (2.227, 0.211, 1.7995),  # 5
        (-6.123, 0.627, None),
        (0.0, 0.91, None),
        (5.979, 0.132, 1.713),
        (-1.96, d9, None),
        (-1.295, 0.094, 1.8052),  # 10
        (2.581, 0.046, None),
        (-68.16, 0.366, 1.713),
        (-1.463, d13, None),
        (2.071, 0.294, 1.713),
        (-4.225, 0.566, None),  # 15
        (0.0, 1.27, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
