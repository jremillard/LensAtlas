"""Lens for a micromirror projector: condenser that images the end of a light rod on the panel, magnification 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 7.7  # of the object

ASPHERES = {  # surface: K
    2: (-0.5,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-548.92, 5.5, 1.62041),  # 1
    (-11.206, 8.8, None),
    (188.672, 1.5, 1.7552),
    (14.311, 10.0, 1.62041),
    (-18.584, 0.0, None),  # 5
    (0.0, 75.6, None),
    (40.1, 5.5, 1.62041),
    (0.0, 0.0, None),
    (0.0, 18.731, 1.5168),
    (0.0, 19.572, 1.5168),  # 10
    (0.0, 3.192, None),
    (0.0, 2.823, 1.5168),
    (0.0, 0.6335892, None),  # 13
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
