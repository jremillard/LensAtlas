"""Zoom projection lens, 15 to 30 mm F/1.5, five plastic lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d2, d4, d11
    1: (1.911, 24.114, 8.49),
    2: (25.018, 1.007, 9.38),
}

ASPHERES = {  # surface: K
    3: (-2.41830036,),
    5: (-9.8941031,),
}  # fmt: skip


def rows(d2, d4, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (54.086, 4.0, 1.49168),  # 1
        (-324.17, d2, None),
        (-28.5309960741, 1.6, 1.49168),
        (38.425, d4, None),
        (31.8695033074, 3.631, 1.49168),  # 5
        (-28.253, 0.1, None),
        (9.725, 5.0, 1.49168),
        (-21.155, 4.0, 1.59028),
        (7.2951, 1.932, None),
        (15.403, 6.0, 1.6053),  # 10
        (-33.791, d11, None),  # 11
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
print(json.dumps(out))
