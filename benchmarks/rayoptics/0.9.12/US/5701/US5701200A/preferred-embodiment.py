"""Solid plastic relay for endoscopes, polycarbonate and acrylic, F/7.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it
DISTANCE = 3.4  # of the object
OBJECT_INDEX = 1.49

ASPHERES = {  # surface: K
    1: (-1.061,),
    2: (-2.405,),
    3: (-2.405,),
    4: (-1.061,),
    5: (-1.061,),
    6: (-2.405,),
    7: (-2.405,),
    8: (-1.061,),
    9: (-1.061,),
    10: (-2.405,),
    11: (-2.405,),
    12: (-1.061,),
    13: (-1.061,),
    14: (-2.405,),
    15: (-2.405,),
    16: (-1.061,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.02, 4.538, 1.548),  # 1
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),  # 5
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),
    (-3.798, 8.477, 1.585),  # 10
    (3.798, 4.538, 1.548),
    (-2.02, 6.8, 1.49),
    (2.02, 4.538, 1.548),
    (-3.798, 8.477, 1.585),
    (3.798, 4.538, 1.548),  # 15
    (-2.02, 3.4, 1.49),  # 16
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
