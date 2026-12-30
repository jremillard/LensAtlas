"""Zoom projection lens, 15 elements, 15.95 to 30.96 mm, f/2.29 to 3.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (5.58, 22.22, 34.0, 0.4792461),
    2: (6.55, 7.36, 47.89, 0.4764942),
    3: (1.48, 1.05, 59.27, 0.4626279),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-74.2197, 6.98954e-05, -2.52692e-07, 2.01273e-09, -9.38895e-12, 2.55254e-14),
    20: (-70.888, 9.74075e-06, 4.70139e-08, -9.24242e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (125.911, 1.4, 1.6968),  # 1
        (83.333, d2, None),
        (69.378, 2.25, 1.80139),
        (15.11, 4.94, None),
        (-49.116, 1.8, 1.801),  # 5
        (22.6, 5.09, 1.74077),
        (-40.327, 4.32, None),
        (-12.563, 3.26, 1.6968),
        (-27.112, 0.2, None),
        (573.647, 3.93, 1.8042),  # 10
        (-26.603, 0.72, None),
        (-21.407, 2.0, 1.48749),
        (-57.392, d13, None),
        (27.415, 5.35, 1.497),
        (-118.196, 0.03, None),  # 15
        (37.269, 3.42, 1.48749),
        (248.659, 5.5, None),
        (-34.573, 1.06, 1.8042),
        (17.779, 5.97, 1.58313),
        (-92.701, 0.2, None),  # 20
        (35.109, 6.5, 1.58913),
        (-27.366, 0.2, None),
        (-841.004, 4.46, 1.8042),
        (16.832, 6.51, 1.48749),
        (-57.402, d25, None),  # 25
        (77.807, 3.0, 1.8042),
        (-219.463, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d29, None),  # 29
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
