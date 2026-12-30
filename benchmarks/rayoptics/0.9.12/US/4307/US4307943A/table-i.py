"""Zoom lens, 13 elements, 101 to 195 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (2.81, 31.68, 3.72, 39.09288),
    2: (18.84, 14.89, 4.5, 39.00299),
    3: (25.51, 1.33, 11.37, 38.99228),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (69.077, 3.0, 1.7847),  # 1
        (44.817, 10.0, 1.5101),
        (-213.552, 0.3, None),
        (92.077, 3.5, 1.5101),
        (142.825, d5, None),  # 5
        (600.754, 2.0, 1.6583),
        (69.943, 3.5, None),
        (-71.613, 2.0, 1.691),
        (32.133, 4.76, 1.8467),
        (76.984, d10, None),  # 10
        (74.163, 2.0, 1.7847),
        (39.674, 6.29, 1.5638),
        (-96.905, d13, None),
        (78.588, 3.0, 1.5101),
        (693.028, 0.3, None),  # 15
        (26.46, 5.826, 1.5101),
        (427.148, 2.0, 1.8061),
        (45.219, 4.81, None),
        (0.0, 40.26, None),
        (-18.927, 2.0, 1.7725),  # 20
        (-53.001, 0.3, None),
        (412.053, 3.42, 1.6727),
        (-53.841, d23, None),  # 23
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
