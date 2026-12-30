"""Eyepiece, 5 elements, 16.9 mm, f/2.253. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K
    1: (-2.293,),
    3: (-7.017,),
    4: (-2.174,),
    7: (1.267,),
    9: (-5.605,),
    10: (-2.152,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.483, 4.596, 1.713),  # 1
    (-64.19, 0.179, None),
    (13.918, 3.926, 1.632),
    (5.348, 2.103, None),
    (14.05, 6.695, 1.668),  # 5
    (-84.85, 0.129, None),
    (17.98, 4.6285, 1.4565),
    (-15.95, 0.0996, None),
    (10.36, 1.53, 1.649),
    (5.307, 3.26, None),  # 10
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
