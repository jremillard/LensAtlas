"""Zoom lens, 8 elements, 1 to 1.40624 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (0.64716, 0.958176),
    2: (0.026095, 1.128716),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-4.27439, 0.041752, 1.68893),  # 1
        (2.13568, 0.107043, None),
        (-2.86159, 0.036533, 1.51633),
        (2.34037, 0.058975, None),
        (10.3721, 0.085331, 1.80518),  # 5
        (-2.45025, d6, None),
        (0.87675, 0.076459, 1.62041),
        (2.6544, 0.005219, None),
        (0.54365, 0.092899, 1.62041),
        (1.31794, 0.005219, None),  # 10
        (0.46186, 0.076459, 1.734),
        (0.96085, 0.020221, None),
        (2.50278, 0.077764, 1.80518),
        (0.33498, 0.05219, None),
        (20.0732, 0.039926, 1.80518),  # 15
        (-1.43775, d16, None),  # 16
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
out["f_front"] = focal_length(build(table[0:6]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
