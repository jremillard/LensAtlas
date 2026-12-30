"""Mirror telescope zoom for long-range cameras, 600 to 3200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (103.9696, 6.9232, 2.3896),
    2: (27.651, 17.9878, 67.6435),
    3: (4.0, 105.2295, 4.0529),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-10.139924,),
}  # fmt: skip


def rows(d8, d16, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-421.5798282484, -158.75, "mirror"),  # 1
        (-219.3006502264, 105.23, "mirror"),
        (-8.5, 3.5, 1.71736),
        (-34.7768, 6.5, 1.67003),
        (-10.8449, 6.6527, None),  # 5
        (-199.1567, 10.0, 1.43875),
        (-11.8026, 3.0, 1.55836),
        (-31.8803, d8, None),
        (-150.6013, 5.165, 1.43875),
        (-72.8013, 3.0, 1.55836),  # 10
        (-104.8341, 1.0, None),
        (40.2247, 9.67, 1.43875),
        (-102.3383, 1.0, None),
        (128.1979, 3.0, 1.55836),
        (22.7906, 12.0, 1.43875),  # 15
        (-95.6686, d16, None),
        (-32.4758, 4.0, 1.43875),
        (-178.3732, 5.0, 1.55836),
        (-62.2693, d19, None),
        (0.0, 12.5, 1.5168),  # 20
        (0.0, 37.5, 1.5168),
        (0.0, 8.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 5.7998, None),  # 25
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
