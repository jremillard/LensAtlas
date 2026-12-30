"""Zoom lens, 10 elements, 1 to 2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14, d20
    1: (0.0452, 0.5866, 0.584, 1.18385),
    2: (0.6149, 0.0794, 0.5215, 1.186502),
}


def rows(d4, d10, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (1.2951, 0.0619, 1.8052),  # 1
        (0.8635, 0.0813, None),
        (0.905, 0.3081, 1.67),
        (0.0, d4, None),
        (-11.9533, 0.0465, 1.717),  # 5
        (0.5006, 0.1613, None),
        (-0.958, 0.0387, 1.7212),
        (11.836, 0.0039, None),
        (1.177, 0.0774, 1.8052),
        (-2.833, d10, None),  # 10
        (0.7287, 0.0387, 1.7212),
        (0.5445, 0.0126, None),
        (0.8256, 0.0665, 1.6779),
        (11.3668, d14, None),
        (0.8782, 0.0993, 1.6779),  # 15
        (-0.9042, 0.0954, None),
        (-0.6783, 0.0672, 1.7618),
        (0.9656, 0.0972, None),
        (6.7646, 0.0848, 1.7545),
        (-0.9498, d20, None),  # 20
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
