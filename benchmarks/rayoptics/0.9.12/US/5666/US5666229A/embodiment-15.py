"""Zoom lens for a compact camera, 10 elements, 38.7878 to 110.515 mm, f/4.3 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d13, d19
    1: (2.0721, 4.6465, 2.2605, 15.3209, 9.8656),
    2: (16.1372, 1.507, 5.4, 1.2558, 50.5415),
}


def rows(d4, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (29.9937, 1.507, 1.80518),  # 1
        (19.792, 0.628, None),
        (19.4934, 4.144, 1.5168),
        (-172.1624, d4, None),
        (-19.5053, 1.256, 1.79668),  # 5
        (17.5758, 1.758, 1.86074),
        (114.1474, d7, None),
        (-105.8093, 1.884, 1.5186),
        (-19.5673, d9, None),
        (0.0, 1.884, None),  # 10
        (35.8829, 3.014, 1.58913),
        (-12.3374, 1.256, 1.80518),
        (-24.2023, d13, None),
        (-94.6287, 2.888, 1.80518),
        (-24.2511, 0.628, None),  # 15
        (-64.1029, 1.381, 1.84042),
        (668.0727, 4.395, None),
        (-15.3384, 1.507, 1.77279),
        (-561.08, d19, None),  # 19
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
