"""Mirror telescope zoom for long-range cameras, 600 to 3200 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d18
    1: (90.9132, 4.0, 2.0),
    2: (25.414, 14.9275, 56.5726),
    3: (4.0, 90.9132, 2.0),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
    2: (-5.974761,),
    3: (-0.499454,),
}  # fmt: skip


def rows(d7, d15, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-422.197453305, -159.7406, "mirror"),  # 1
        (-177.5161584083, 127.0005, "mirror"),
        (-6.106239282, 5.7755, 1.67003),
        (-9.0246, 8.7577, None),
        (-140.7635, 15.0, 1.43875),  # 5
        (-11.2018, 3.0, 1.55836),
        (-27.099, d7, None),
        (260.033, 5.165, 1.43875),
        (-106.2585, 2.5, 1.55836),
        (-186.5325, 1.0, None),  # 10
        (43.9105, 7.8116, 1.43875),
        (-91.1651, 1.0, None),
        (82.3824, 2.5, 1.55836),
        (20.605, 9.7747, 1.43875),
        (-122.9296, d15, None),  # 15
        (-45.4795, 2.5, 1.43875),
        (203.338, 3.3017, 1.55836),
        (-195.6349, d18, None),
        (0.0, 12.5, 1.5168),
        (0.0, 37.5, 1.5168),  # 20
        (0.0, 0.1, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 5.7998, None),  # 24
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
