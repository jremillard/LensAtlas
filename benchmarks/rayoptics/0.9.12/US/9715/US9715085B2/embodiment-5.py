"""Eyepiece, 4 elements, 15.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8
    1: (14.412,),
    2: (15.181,),
    3: (13.651,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0005971, 1.214e-05, -3.283e-07, 5.334e-09),
    3: (0.0, 0.0001542, -8.198e-06, 2.191e-07, -2.195e-09),
    4: (0.0, 0.0004589, -7.348e-07, 1.109e-07, -1.14e-09),
    5: (0.0, 0.0004188, 6.501e-06, -1.314e-07, 1.579e-09),
    8: (0.0, 0.0001016, 1.418e-06, -1.573e-08, 1.891e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-10.185, 5.427, 1.63278),  # 1
        (-11.659, 0.1, None),
        (20.779, 5.377, 1.52538),
        (-8.955, 1.637, None),
        (-8.23, 1.692, 1.63278),  # 5
        (-168.167, 1.04, None),
        (-42.542, 4.477, 1.52538),
        (-9.754, d8, None),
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
