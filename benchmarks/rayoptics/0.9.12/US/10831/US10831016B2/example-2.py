"""Eyepiece for an electronic viewfinder, 4 elements, 14.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.74  # no value depends on it

POSITIONS = {  # d8
    1: (1.45,),
    2: (1.23,),
    3: (1.9,),
    4: (1.01,),
}

ASPHERES = {  # surface: K, A4
    2: (0.0, 0.000191),
    3: (-1.0, -0.000229),
    8: (0.0, 0.000171),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (22.07, 4.36, 1.535),  # 1
        (-9.92, 2.7, None),
        (-5.72, 3.11, 1.636),
        (-15.04, 0.22, None),
        (26.99, 3.49, 1.535),  # 5
        (-34.56, 0.23, None),
        (230.09, 3.67, 1.535),
        (-16.03, d8, None),
        (0.0, 0.7, 1.492),
        (0.0, 18.0, None),  # 10
        (0.0, 0.0, None),  # 11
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
out["dioptre_4"] = None  # this program cannot calculate it
print(json.dumps(out))
