"""Telephoto lens with attachment, 10 elements, 800 mm, f/11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (269.35, 15.0, 1.43387),  # 1
    (-167.16, 0.57, None),
    (-175.34, 5.0, 1.8061),
    (-582.43, 0.5, None),
    (221.05, 11.0, 1.48749),  # 5
    (-1181.46, 148.2, None),
    (78.47, 4.0, 1.70154),
    (612.19, 2.5, 1.713),
    (54.91, 119.6, None),
    (26.47, 1.0, 1.713),  # 10
    (17.37, 1.8, None),
    (52.69, 5.55, 1.5927),
    (-25.91, 3.04, None),
    (-25.18, 1.0, 1.7859),
    (86.21, 9.46, None),  # 15
    (85.09, 8.7, 1.50137),
    (-22.73, 0.15, None),
    (-56.57, 1.2, 1.72342),
    (109.91, 79.284688, None),  # 19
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
