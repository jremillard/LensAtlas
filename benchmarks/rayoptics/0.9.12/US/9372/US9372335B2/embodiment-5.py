"""Eyepiece of a single-lens reflex finder, behind a pentaprism, 3 elements, 55.41 to 51.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5
    1: (2.297, 2.935),
    2: (3.637, 1.595),
    3: (0.677, 4.555),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.629e-05, 3e-07, 0.0),
    5: (0.0, 9.796e-05, -7.658e-07, 2.36e-09),
    6: (0.0, 0.0, 2.5e-07, 0.0),
    7: (0.0, -3.834e-05, 5.187e-07, -7.36e-10),
}  # fmt: skip


def rows(d3, d5):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, 18.7, None),  # 1
        (-10.665, 6.5, 1.52538),
        (-12.585, d3, None),
        (22.565, 5.6, 1.52538),
        (-59.573, d5, None),  # 5
        (-27.161, 2.55, 1.62133),
        (-389.992, 1.922, None),
        (0.0, 69.248, 1.51633),
        (0.0, 2.55, None),  # 9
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
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
out["image_3"] = None  # this program cannot calculate it
print(json.dumps(out))
