"""Zoom lens, 9 elements, 29 to 87 mm, f/3.6 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (2.38, 11.56, 8.387065),
    2: (9.3, 5.44, 26.538805),
    3: (17.25, 1.5, 55.690132),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.8377e-05, -6.7182e-08, 1.8937e-09),
    14: (0.0, 5.0282e-05, 6.3151e-08, 1.3732e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-45.105, 1.49, 1.84666),  # 1
        (-103.298, 0.1, None),
        (168.248, 2.5, 1.804),
        (-55.228, d4, None),
        (-18.337, 1.34, 1.83481),  # 5
        (13.552, 3.4, 1.80518),
        (-89.886, 0.39, None),
        (22.623, 4.12, 1.48749),
        (-10.914, 2.19, 1.84666),
        (-50.413, 1.07, None),  # 10
        (56.681, 2.85, 1.73077),
        (-16.274, 0.74, None),
        (0.0, d13, None),
        (-106.115, 2.85, 1.58547),
        (-28.684, 4.08, None),  # 15
        (-11.904, 1.39, 1.7725),
        (691.199, d17, None),  # 17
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
