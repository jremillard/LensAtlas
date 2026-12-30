"""Zoom lens, 8 elements, 235.3 mm, f/11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 379.18  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (187.328, 8.4, 1.651),  # 1
    (78.6647, 31.8409, None),
    (68.7752, 11.28, 1.651),
    (-147.852, 7.2, 1.526),
    (385.7787, 0.5, None),  # 5
    (35.0314, 6.48, 1.633),
    (30.6058, 25.941, None),
    (-70.4804, 6.48, 1.746),
    (1518.4936, 4.4984, None),
    (-4192.0727, 7.2, 1.591),  # 10
    (-25.5272, 11.68, 1.645),
    (-67.6515, 0.5, None),
    (-2415.7485, 8.4, 1.651),
    (-294.0486, 450.261, None),  # 14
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
out["m"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
