"""Whole endoscope with three relays, 19 pieces of glass or plastic, 110 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.081  # no value depends on it
DISTANCE = 8.6  # of the object

ASPHERES = {  # surface: K
    10: (-0.3,),
    14: (-3.45,),
    17: (-4.3,),
    21: (1.08,),
    25: (-7.2,),
    28: (-1.8,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.536),  # 1
    (0.53, 0.4, None),
    (0.0, 2.0, 1.8126),
    (0.0, 1.0, 1.8126),
    (0.0, 1.3, 1.536),  # 5
    (-1.2, 2.4, None),
    (0.0, 4.2, 1.8126),
    (0.0, 2.8, 1.8126),
    (0.0, 0.3, None),
    (3.7, 1.5, 1.536),  # 10
    (0.0, 29.2, 1.7762),
    (0.0, 1.5, 1.595),
    (3.12, 1.5, 1.536),
    (-4.31, 0.5, None),
    (0.0, 29.2, 1.7762),  # 15
    (0.0, 1.5, 1.536),
    (-5.12, 2.3, None),
    (0.0, 2.2, None),
    (0.0, 25.0, 1.8126),
    (0.0, 0.3, None),  # 20
    (4.47, 1.5, 1.536),
    (0.0, 19.6, 1.7762),
    (0.0, 2.3, None),
    (0.0, 2.2, None),
    (3.42, 1.5, 1.536),  # 25
    (0.0, 25.0, 1.8126),
    (0.0, 1.5, 1.536),
    (-5.12, 0.3, None),
    (0.0, 25.0, 1.8126),
    (0.0, 5.52, None),  # 30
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
