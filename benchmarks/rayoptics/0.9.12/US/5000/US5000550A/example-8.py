"""Zoom lens, 13 elements, 68 to 36 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d19, d25
    1: (1.3, 19.74, 0.96, 60.823509),
    2: (12.45, 11.18, 9.51, 54.230093),
    3: (34.62, 2.63, 18.06, 47.61444),
}


def rows(d8, d15, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (197.332, 2.2, 1.7725),  # 1
        (58.219, 4.91, None),
        (-401.106, 3.84, 1.72825),
        (-81.77, 4.92, None),
        (-95.574, 2.0, 1.883),  # 5
        (46.047, 2.69, None),
        (53.714, 4.89, 1.78472),
        (202.723, d8, None),
        (94.551, 1.6, 1.84666),
        (38.625, 4.99, 1.6968),  # 10
        (-318.444, 0.15, None),
        (71.204, 3.87, 1.816),
        (-184.839, 0.15, None),
        (37.294, 3.99, 1.60311),
        (52.421, d15, None),  # 15
        (-261.253, 2.18, 1.78472),
        (-64.727, 1.5, 1.6968),
        (71.914, 2.0, None),
        (0.0, d19, None),
        (-62.361, 1.6, 1.78472),  # 20
        (48.251, 2.04, None),
        (-197.815, 2.54, 1.7725),
        (-54.118, 0.15, None),
        (66.696, 4.94, 1.816),
        (-62.862, d25, None),  # 25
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
