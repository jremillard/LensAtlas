"""Solid plastic relay for endoscopes, TPX and polycarbonate, F/6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 2.175  # of the object
OBJECT_INDEX = 1.586

ASPHERES = {  # surface: K
    1: (-21.023,),
    2: (-1.002,),
    3: (-1.002,),
    4: (-21.023,),
    5: (-21.023,),
    6: (-1.002,),
    7: (-1.002,),
    8: (-21.023,),
    9: (-21.023,),
    10: (-1.002,),
    11: (-1.002,),
    12: (-21.023,),
    13: (-21.023,),
    14: (-1.002,),
    15: (-1.002,),
    16: (-21.023,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.713, 4.735, 1.548),  # 1
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),  # 5
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),
    (-3.761, 7.016, 1.466),  # 10
    (3.761, 4.735, 1.548),
    (-16.713, 4.35, 1.586),
    (16.713, 4.735, 1.548),
    (-3.761, 7.016, 1.466),
    (3.761, 4.735, 1.548),  # 15
    (-16.713, 2.175, 1.586),  # 16
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
print(json.dumps(out))
