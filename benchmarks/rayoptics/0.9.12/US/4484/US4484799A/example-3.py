"""Wide-angle zoom lens, 8 elements, 1 to 1.540815 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (0.941044, 1.285346),
    2: (0.174093, 1.625488),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (1.388813, 0.053774, 1.80518),  # 1
        (0.667942, 0.305839, None),
        (-32.080306, 0.047052, 1.7859),
        (1.0746, 0.016804, None),
        (0.926169, 0.159977, 1.80518),  # 5
        (11.379693, d6, None),
        (3.793155, 0.062176, 1.72),
        (-2.792763, 0.006722, None),
        (0.734003, 0.075284, 1.72),
        (3.010675, 0.1895167, None),  # 10
        (-1.634778, 0.188209, 1.80518),
        (0.840651, 0.047052, None),
        (-55.673176, 0.094104, 1.77252),
        (-0.814157, 0.006727, None),
        (-10.696839, 0.048712, 1.72342),  # 15
        (-4.99349, d16, None),  # 16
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[0:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
