"""Whole endoscope with three relays, 12 pieces of glass or plastic, 110 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.078  # no value depends on it
DISTANCE = 8.6  # of the object

ASPHERES = {  # surface: K
    11: (5.3,),
    15: (-2.7,),
    17: (11.3,),
    20: (-1.0,),
    21: (-10.7,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.7762),  # 1
    (0.6, 0.8, None),
    (0.0, 1.8, 1.7762),
    (0.0, 0.7, 1.7762),
    (0.0, 1.0, 1.7762),  # 5
    (-1.6, 2.9, None),
    (0.0, 3.0, 1.7762),
    (0.0, 4.0, 1.7762),
    (-4.6, 0.3, None),
    (0.0, 31.0, 1.8126),  # 10
    (4.5, 0.01, None),
    (2.7, 28.0, 1.7762),
    (0.0, 2.0, None),
    (0.0, 2.1, None),
    (7.6, 28.0, 1.7762),  # 15
    (0.0, 0.3, None),
    (7.1, 20.5, 1.7762),
    (0.0, 2.0, None),
    (0.0, 2.0, None),
    (5.62, 31.0, 1.7762),  # 20
    (-6.8, 0.3, None),
    (0.0, 31.0, 1.7762),
    (0.0, 1.97, None),  # 23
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
