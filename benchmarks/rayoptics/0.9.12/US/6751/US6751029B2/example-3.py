"""Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d22
    1: (0.17, 4.0, 1.11, 0.7, 0.2540144),
    2: (3.06, 1.11, 0.6, 1.21, 0.2671262),
    3: (3.61, 0.56, 1.11, 0.7, 0.2778962),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-2.74811, 0.0827221, -0.0126201, -0.00276345, 0.00955652, 0.0),
    13: (-2934.87, 0.0291161, -0.00149451, -0.00275977, 0.0162846, 0.0),
    16: (-13.7806, 0.144168, -0.0392382, -0.211157, 0.379033, -0.197113),
}  # fmt: skip


def rows(d5, d10, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (11.58, 0.37, 1.84666),  # 1
        (5.42, 1.95, 1.696797),
        (-57.296, 0.05, None),
        (4.421, 0.95, 1.696797),
        (10.702, d5, None),  # 5
        (9.879, 0.19, 1.882997),
        (1.265, 0.65, None),
        (-1.638, 0.19, 1.757028),
        (1.51, 0.73, 1.84666),
        (-4.811, d10, None),  # 10
        (0.0, 0.35, None),
        (1.53, 0.93, 1.583126),
        (-295.028, 0.05, None),
        (2.002, 0.21, 1.84666),
        (1.283, d15, None),  # 15
        (2.135, 0.93, 1.583126),
        (-1.587, 0.19, 1.84666),
        (-3.839, d18, None),
        (0.0, 0.62, 1.5168),
        (0.0, 0.29, 1.55232),  # 20
        (0.0, 0.19, 1.55671),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
