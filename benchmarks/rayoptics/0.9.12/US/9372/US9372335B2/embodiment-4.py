"""Eyepiece of a single-lens reflex finder, behind a pentaprism, 3 elements, 56.58 to 52.31 mm. RayOptics 0.9.12.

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
    3: (0.0, -3.235e-05, 2.82e-07, 0.0),
    5: (0.0, 7.803e-05, -6.294e-07, 2.078e-09),
    6: (0.0, 0.0, 2.073e-07, 0.0),
    7: (0.0, -2.931e-05, 4.685e-07, -7.35e-10),
}  # fmt: skip


def rows(d3, d5):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (0.0, 18.7, None),  # 1
        (-11.233, 6.8, 1.52538),
        (-12.9, d3, None),
        (22.081, 5.6, 1.52538),
        (-73.126, d5, None),  # 5
        (-34.555, 2.55, 1.62133),
        (158.437, 1.922, None),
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
