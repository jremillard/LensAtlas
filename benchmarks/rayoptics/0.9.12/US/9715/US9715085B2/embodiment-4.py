"""Eyepiece, 4 elements, 15.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.78  # no value depends on it

POSITIONS = {  # d8
    1: (14.635,),
    2: (15.377,),
    3: (13.896,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0003108, 5.082e-06, -5.033e-07, 1.325e-08),
    3: (0.0, -0.0004201, 2.37e-06, 1.952e-08, -4.422e-10),
    4: (0.0, 0.0005559, -1.453e-06, 6.833e-08, 7.113e-11),
    5: (0.0, 0.0003788, 1.427e-06, -1.306e-08, 7.963e-10),
    8: (0.0, 9.304e-05, 1.651e-06, -1.311e-08, 2.71e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-7.757, 4.46, 1.62133),  # 1
        (-20.458, 0.098, None),
        (9.671, 6.584, 1.52538),
        (-8.671, 1.689, None),
        (-8.39, 1.666, 1.62133),  # 5
        (-44.103, 0.931, None),
        (-27.233, 3.944, 1.52538),
        (-9.547, d8, None),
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
out["dioptre_1"] = None  # this program cannot calculate it
out["dioptre_2"] = None  # this program cannot calculate it
out["dioptre_3"] = None  # this program cannot calculate it
print(json.dumps(out))
