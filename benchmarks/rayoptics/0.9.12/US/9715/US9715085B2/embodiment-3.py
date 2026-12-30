"""Eyepiece, 4 elements, 16.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.83  # no value depends on it

POSITIONS = {  # d8
    1: (14.494,),
    2: (15.33,),
    3: (13.662,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001271, -6.176e-06, 6.013e-07, -1.114e-08),
    3: (0.0, -0.0001168, 1.096e-06, -1.354e-08, -1.83e-10),
    4: (0.0, 0.0004346, 7.328e-07, 1.183e-08, -5.137e-10),
    5: (0.0, 0.0004651, 1.506e-06, -1.745e-08, 1.867e-10),
    8: (0.0, 0.0001161, 1.067e-06, -7.413e-09, 8.186e-11),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-7.731, 5.589, 1.63278),  # 1
        (-11.893, 0.104, None),
        (11.78, 5.939, 1.52538),
        (-11.718, 1.598, None),
        (-9.127, 1.768, 1.63278),  # 5
        (-763.903, 1.208, None),
        (-46.617, 4.393, 1.52538),
        (-10.427, d8, None),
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
