"""Eyepiece, 8 elements, 17.5 to 8.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.44  # no value depends on it

POSITIONS = {  # d1, d4, d9, d14
    1: (17.2, 18.89, 18.44, -14.492936),
    2: (14.7, 10.83, 29.7, -17.702047),
    3: (15.1, 0.7, 42.3, -20.159397),
}

ASPHERES = {  # surface: K
    4: (-0.72,),
}  # fmt: skip


def rows(d1, d4, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-114.92, 1.5, 1.8052),
        (60.0, 8.1, 1.6935),
        (-24.468, d4, None),
        (80.0, 2.0, 1.8052),  # 5
        (34.0, 12.2, 1.7292),
        (-64.0, 0.2, None),
        (36.5, 6.5, 1.6516),
        (170.0, d9, None),
        (-64.0, 1.2, 1.5168),  # 10
        (36.5, 3.7, None),
        (-36.5, 4.5, 1.7174),
        (-17.5, 1.5, 1.5168),
        (66.438, d14, None),  # 14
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
