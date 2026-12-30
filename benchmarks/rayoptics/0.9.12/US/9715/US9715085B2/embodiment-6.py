"""Eyepiece, 4 elements, 16.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8
    1: (14.456,),
    2: (15.262,),
    3: (13.656,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0001799, -2.918e-06, 2.131e-07, -2.541e-09),
    3: (0.0, -6.763e-05, -1.996e-06, 1.147e-07, -1.439e-09),
    4: (0.0, 0.0004375, 1.453e-06, 7.849e-08, -1.053e-09),
    5: (0.0, 0.0005088, 5.31e-06, -1.182e-07, 1.359e-09),
    8: (0.0, 0.00012, 7.596e-07, -8.277e-09, 1.195e-10),
}  # fmt: skip


def rows(d8):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-9.831, 5.703, 1.63278),  # 1
        (-12.822, 0.102, None),
        (16.792, 5.489, 1.52538),
        (-9.121, 1.549, None),
        (-8.32, 1.734, 1.63278),  # 5
        (-368.548, 1.124, None),
        (-45.886, 4.62, 1.52538),
        (-9.979, d8, None),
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
