"""Zoom lens, 10 elements, 80.02 to 193.905 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d17
    1: (3.12, 10.0, 48.109, 69.1),
    2: (29.93, 7.914, 23.361, 69.1),
    3: (34.13, 25.583, 1.5, 69.1),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (81.696, 3.0, 1.785),  # 1
        (56.586, 9.0, 1.517),
        (-645.055, 0.35, None),
        (177.622, 3.4, 1.517),
        (478.244, d5, None),  # 5
        (-349.635, 2.8, 1.517),
        (152.834, d7, None),
        (-96.724, 1.8, 1.658),
        (26.756, 4.5, 1.785),
        (60.178, d10, None),  # 10
        (29.226, 8.5, 1.569),
        (-26.067, 1.5, 1.785),
        (-295.353, 14.002, None),
        (276.742, 3.6, 1.785),
        (-36.733, 6.452, None),  # 15
        (-21.177, 1.5, 1.673),
        (-136.403, d17, None),  # 17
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
