"""Solid plastic relay for endoscopes, polystyrene and acrylic, F/7.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.18  # no value depends on it
DISTANCE = 2.175  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K
    1: (-1.047,),
    2: (-2.12,),
    3: (-2.12,),
    4: (-1.047,),
    5: (-1.047,),
    6: (-2.12,),
    7: (-2.12,),
    8: (-1.047,),
    9: (-1.047,),
    10: (-2.12,),
    11: (-2.12,),
    12: (-1.047,),
    13: (-1.047,),
    14: (-2.12,),
    15: (-2.12,),
    16: (-1.047,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.841, 3.839, 1.548),  # 1
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),  # 5
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),
    (-3.243, 12.972, 1.59),  # 10
    (3.243, 3.839, 1.548),
    (-1.841, 4.35, 1.49),
    (1.841, 3.839, 1.548),
    (-3.243, 12.972, 1.59),
    (3.243, 3.839, 1.548),  # 15
    (-1.841, 2.175, 1.49),  # 16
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
