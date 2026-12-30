"""Viewfinder, 6 elements, angular magnification 0.508 to 1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6
    1: (26.596, 27.562),
    2: (7.024, 39.572),
    3: (0.5, 51.582),
}

ASPHERES = {  # surface: K
    1: (-5.000107,),
    3: (-4.608165,),
    7: (-2.316301,),
    11: (-1.0075,),
}  # fmt: skip


def rows(d2, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-42.13, 1.148, 1.713),  # 1
        (46.17, d2, None),
        (24.515, 5.0, 1.4914),
        (-13.289, 0.5, None),
        (-9.178, 1.5, 1.584),  # 5
        (-10.782, d6, None),
        (16.809, 3.4, 1.4914),
        (-57.466, 25.5, None),
        (-94.616, 1.3, 1.584),
        (9.209, 0.5, None),  # 10
        (8.0, 3.7, 1.4914),
        (-13.181, 13.0, None),
        (0.0, 0.0, None),  # 13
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
