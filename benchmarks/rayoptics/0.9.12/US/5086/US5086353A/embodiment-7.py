"""Viewfinder, 7 elements, angular magnification 0.468 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (23.095, 26.33),
    2: (6.15, 38.21),
    3: (0.5, 50.09),
}

ASPHERES = {  # surface: K
    2: (-0.400864,),
    4: (-0.259768,),
    6: (-0.324256,),
    8: (-0.533402,),
    9: (-1.6,),
    13: (-1.0075,),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (29.038, 1.2, 1.584),  # 1
        (35.181, 2.0, None),
        (-28.105, 1.2, 1.584),
        (28.253, d4, None),
        (-131.19, 4.0, 1.4914),  # 5
        (-17.96, 1.0, None),
        (83.472, 2.5, 1.4914),
        (-22.843, d8, None),
        (14.3, 3.4, 1.4914),
        (-75.0, 25.5, None),  # 10
        (-94.616, 1.3, 1.584),
        (9.209, 0.5, None),
        (8.0, 3.7, 1.4914),
        (-13.181, 13.0, None),
        (0.0, 0.0, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
