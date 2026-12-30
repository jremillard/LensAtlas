"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.62 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (0.929, 1.107, 0.086, 0.021, 0.01146864),
    2: (0.398, 0.825, 0.428, 0.487, 0.01088701),
    3: (0.269, 0.663, 0.559, 0.645, 0.01080479),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    1: (-31.3719, -0.1093, 0.56935, -0.51073, 0.0, 0.15006, 0.0, -0.016721),
    2: (3.9995, 0.25235, 0.08786, -0.26471, 0.0, 0.11654, 0.0, 0.026313),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-2.323, 0.209, 1.491),  # 1
        (-2.337, 0.206, None),
        (-2.44, 0.065, 1.713),
        (1.57, d4, None),
        (-36.751, 0.136, 1.7995),  # 5
        (-3.162, 0.009, None),
        (1.697, 0.185, 1.8061),
        (9.81, d8, None),
        (1.449, 0.17, 1.6385),
        (-20.927, d10, None),  # 10
        (-3.12, 0.044, 1.8052),
        (1.203, 0.082, None),
        (-3.521, 0.093, 1.7995),
        (-1.5, 0.074, None),
        (-0.694, 0.065, 1.8052),  # 15
        (2.532, 0.297, 1.6204),
        (-1.035, 0.052, None),
        (13.482, 0.252, 1.7552),
        (-1.541, d19, None),
        (2.887, 0.214, 1.6516),  # 20
        (-4.73, 0.642, None),
        (0.0, 1.03, 1.5163),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
