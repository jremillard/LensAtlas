"""Eyepiece for an electronic viewfinder, 3 elements, 16.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6
    1: (1.99,),
    2: (1.72,),
    3: (2.57,),
    4: (1.46,),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.000131, 0.0),
    3: (-2.04, -6.75e-05, 0.0),
    6: (-1.98, -3.38e-05, 4.01e-08),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (27.29, 6.08, 1.851),  # 1
        (-15.21, 3.19, None),
        (-9.53, 2.8, 1.651),
        (477.19, 0.3, None),
        (220.12, 7.13, 1.768),  # 5
        (-13.95, d6, None),
        (0.0, 0.8, 1.492),
        (0.0, 22.0, None),
        (0.0, 0.0, None),  # 9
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
