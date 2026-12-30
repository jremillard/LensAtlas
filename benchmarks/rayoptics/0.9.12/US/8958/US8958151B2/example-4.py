"""Eyepiece, 9 elements, 17.5 to 8.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.44  # no value depends on it

POSITIONS = {  # d1, d4, d11, d16
    1: (18.5, 18.39, 15.58, -13.523267),
    2: (15.2, 10.69, 26.56, -16.806018),
    3: (15.0, 0.83, 38.9, -19.28785),
}

ASPHERES = {  # surface: K
    4: (-0.58,),
}  # fmt: skip


def rows(d1, d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-123.327, 1.5, 1.80518),
        (60.0, 8.2, 1.6935),
        (-25.0, d4, None),
        (119.051, 4.5, 1.72916),  # 5
        (-150.0, 0.2, None),
        (90.0, 1.8, 1.80518),
        (31.5, 10.8, 1.72916),
        (-180.0, 0.2, None),
        (40.0, 5.5, 1.6968),  # 10
        (180.0, d11, None),
        (-93.795, 1.3, 1.5168),
        (35.308, 4.0, None),
        (-32.884, 4.0, 1.7552),
        (-18.5, 1.5, 1.5168),  # 15
        (60.0, d16, None),  # 16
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
