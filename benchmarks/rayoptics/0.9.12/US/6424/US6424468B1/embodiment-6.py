"""Viewfinder eyepiece for a single-lens reflex camera, 60.3 to 63.2 mm, 4 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13
    1: (4.9, 1.7, 18.2),
    2: (3.3, 3.3, 20.0),
    3: (1.2, 5.4, 20.1),
}

ASPHERES = {  # surface: K, A2, A4
    5: (0.0, -8e-05, -1e-10),
}  # fmt: skip


def rows(d6, d8, d13):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.2, 1.49108),  # 1
        (0.0, 2.25, None),
        (0.0, 86.518, 1.5168),
        (0.0, 0.5, None),
        (17.632, 6.0, 1.49108),  # 5
        (60.0, d6, None),
        (68.0, 1.0, 1.80518),
        (16.285, d8, None),
        (21.6, 6.1, 1.79631),
        (-32.099, 7.5, 1.72),  # 10
        (67.327, 3.5, None),
        (0.0, 1.0, 1.52216),
        (0.0, d13, None),
        (0.0, 0.0, None),  # 14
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
                coefs=[*terms],  # starts with r^2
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
