"""Zoom lens, 10 elements, 79.977 to 199.775 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d17
    1: (2.538, 17.66, 33.546, 73.46),
    2: (31.108, 4.0, 18.635, 73.46),
    3: (43.929, 8.315, 1.5, 73.46),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (71.898, 3.5, 1.785),  # 1
        (47.938, 8.0, 1.517),
        (-472.407, 0.35, None),
        (128.7, 4.0, 1.517),
        (198.079, d5, None),  # 5
        (-176.961, 1.5, 1.517),
        (82.431, d7, None),
        (-91.809, 1.5, 1.72),
        (22.717, 4.0, 1.762),
        (83.346, d10, None),  # 10
        (30.913, 8.0, 1.531),
        (-23.367, 1.5, 1.785),
        (-116.769, 12.859, None),
        (142.709, 5.446, 1.785),
        (-41.534, 9.466, None),  # 15
        (-22.573, 1.5, 1.785),
        (-76.322, d17, None),  # 17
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
