"""Eyepiece of a single-lens reflex finder, behind a pentaprism, 4 elements, 73.4 to 76.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d3, d5
    1: (22.0, 2.8, 2.7),
    2: (22.0, 5.0, 0.5),
    3: (22.0, 0.4, 5.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.5016, 4.6337e-06, 5.1922e-09, -1.1396e-11),
}  # fmt: skip


def rows(d1, d3, d5):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-18.069, 4.93, 1.90366),
        (-25.552, d3, None),
        (104.236, 5.4, 1.7555),
        (-27.121, d5, None),  # 5
        (-56.134, 2.82, 2.00069),
        (-1159.197, 0.25, None),
        (0.0, 110.53, 1.5168),
        (0.0, 1.3, None),
        (65.035, 4.7, 1.56883),  # 10
        (0.0, 2.0, None),  # 11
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
