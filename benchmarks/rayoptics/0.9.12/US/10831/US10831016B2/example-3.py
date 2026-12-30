"""Eyepiece for an electronic viewfinder, 3 elements, 16.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.81  # no value depends on it

POSITIONS = {  # d6
    1: (1.83,),
    2: (1.57,),
    3: (2.4,),
    4: (1.31,),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 0.00011, 1.16e-06, 0.0),
    3: (-1.14, -0.000194, 1.08e-06, -1.73e-08),
    6: (-0.943, 2.66e-05, 4.53e-08, -1.71e-10),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (82.89, 5.93, 1.694),  # 1
        (-10.11, 2.78, None),
        (-6.27, 1.75, 1.636),
        (-25.61, 0.23, None),
        (183.26, 6.56, 1.694),  # 5
        (-11.34, d6, None),
        (0.0, 0.8, 1.492),
        (0.0, 24.0, None),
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
