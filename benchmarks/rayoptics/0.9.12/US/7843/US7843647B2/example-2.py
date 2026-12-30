"""Zoom lens, 12 elements, 6.36 to 60 mm, f/2.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (1.5322, 22.72841, 9.23659, 2.52172, 0.833682),
    2: (16.37499, 7.26469, 4.47495, 20.12208, 0.833991),
    3: (22.66404, 2.92108, 3.24643, 33.21485, 0.83433),
}

ASPHERES = {  # surface: K, A6, A8
    8: (0.4722, -1.1708e-06, 5.1816e-09),
    17: (-1.2417, -8.0784e-08, 1.5754e-10),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (55.0652, 1.2, 1.80384),  # 1
        (23.7762, 3.6, 1.696797),
        (215.8744, 0.1, None),
        (36.5812, 2.3, 1.49782),
        (2497.9174, d5, None),  # 5
        (60.2908, 1.2, 1.882997),
        (8.5204, 3.3, None),
        (-12.7297, 1.1, 1.5168),
        (10.7779, 2.4, 1.808095),
        (135.4699, d10, None),  # 10
        (0.0, 0.5, None),
        (14.139, 2.3, 1.49782),
        (-19.3654, 2.6, None),
        (-10.6233, 1.1, 1.84666),
        (-19.04, d15, None),  # 15
        (68.4505, 2.2, 1.80432),
        (-18.2949, 0.1, None),
        (9.14, 3.6, 1.49782),
        (-19.6293, 1.1, 1.882997),
        (9.7796, d20, None),  # 20
        (12.6808, 1.9, 1.531717),
        (48.077, 5.2, None),
        (0.0, 1.6, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
