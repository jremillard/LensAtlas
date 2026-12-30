"""Zoom lens, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.14, 2.42, 0.77, 0.16, 0.5127953),
    2: (1.6, 0.95, 0.46, 0.46, 0.5342148),
    3: (2.47, 0.09, 0.77, 0.16, 0.4863483),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-0.764104, -0.011007, -0.0045284),
    16: (-0.505242, -0.0820243, -0.05114),
    17: (-0.794558, 0.00604489, -0.0197443),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (26.2606, 0.1591, 1.92286),  # 1
        (3.2696, 0.9773, 1.834),
        (-14.2675, 0.0341, None),
        (2.9937, 0.5227, 1.834),
        (7.3228, d5, None),  # 5
        (5.7988, 0.1136, 1.883),
        (0.9158, 0.473, None),
        (-1.1341, 0.1136, 1.60311),
        (1.5525, 0.3705, 1.84666),
        (-18.98, d10, None),  # 10
        (1.23083, 0.5682, 1.6935),
        (-13.9119, 0.1136, None),
        (2.2262, 0.1136, 1.92286),
        (1.165, 0.3864, None),
        (0.0, d15, None),  # 15
        (1.21138, 0.4977, 1.58313),
        (-2.79728, d17, None),
        (4.4435, 0.1136, 1.84666),
        (1.22, 0.3977, None),
        (0.0, 0.7955, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
