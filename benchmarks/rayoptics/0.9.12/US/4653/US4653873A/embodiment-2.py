"""Zoom lens, 15 elements, 24.8 to 70 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d21, d26
    1: (30.884, 4.002, 9.33, 40.672617),
    2: (11.715, 10.287, 6.092, 46.603459),
    3: (1.208, 19.613, 1.525, 55.169168),
}


def rows(d9, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (90.049, 1.6, 1.66672),  # 1
        (33.9, 7.6, None),
        (218.528, 4.5, 1.713),
        (-144.319, 0.1, None),
        (102.913, 1.4, 1.64),  # 5
        (41.332, 5.0, None),
        (-149.196, 1.3, 1.755),
        (25.242, 5.5, 1.84666),
        (73.93, d9, None),
        (99.221, 2.3, 1.713),  # 10
        (-176.043, 0.1, None),
        (98.353, 0.9, 1.84666),
        (22.34, 5.0, 1.755),
        (-2907.673, 0.1, None),
        (29.376, 3.7, 1.62041),  # 15
        (-380.375, d16, None),
        (-76.959, 1.9, 1.84666),
        (-26.088, 0.9, 1.713),
        (86.694, 2.3, None),
        (-34.298, 0.9, 1.6968),  # 20
        (144.605, d21, None),
        (-228.816, 3.0, 1.6968),
        (-24.46, 0.1, None),
        (126.483, 7.2, 1.58913),
        (-15.949, 1.1, 1.834),  # 25
        (-57.092, d26, None),  # 26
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
