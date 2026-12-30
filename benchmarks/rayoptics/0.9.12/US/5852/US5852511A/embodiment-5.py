"""Plastic relay for endoscopes, magnification 1, NA 0.1281. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 33.5246  # of the object
OBJECT_INDEX = 1.52566

ASPHERES = {  # surface: K
    1: (-1.0627,),
    3: (-1.0627,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.5508, 21.4755, None),  # 1
    (0.0, 21.4755, None),
    (11.5508, 33.5246, 1.52566),  # 3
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


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
