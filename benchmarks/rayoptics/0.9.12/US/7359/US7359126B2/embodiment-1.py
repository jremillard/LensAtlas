"""Zoom projection lens, 15 elements, 1 to 1.8 mm, f/3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d11, d16, d19, d26, d31
    1: (0.7721, 0.8993, 1.0828, 0.0214, 0.0162, 0.003191),
    2: (0.6748, 0.3278, 1.0783, 0.371, 0.3396, 0.003293),
    3: (0.5532, 0.016, 0.8846, 0.9149, 0.4228, 0.003808),
    4: (0.374, 0.0707, 0.4719, 1.6926, 0.1823, 0.004587),
}


def rows(d8, d11, d16, d19, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (2.8184, 0.4815, 1.48749),  # 1
        (21.9359, 0.0108, None),
        (1.7871, 0.0998, 1.6516),
        (1.1312, 0.3322, None),
        (3.173, 0.0836, 1.713),  # 5
        (1.4978, 0.3582, None),
        (-2.7632, 0.0728, 1.80809),
        (2.7632, d8, None),
        (-5.3595, 0.0809, 1.79952),
        (5.3595, 0.3626, 1.69895),  # 10
        (-1.9863, d11, None),
        (2.0543, 0.2122, 1.6727),
        (18.5933, 0.0108, None),
        (1.6113, 0.0621, 1.618),
        (1.2086, 0.8904, None),  # 15
        (0.0, d16, None),
        (4.5128, 0.2562, 1.43875),
        (-1.1867, 0.081, 1.60562),
        (-1.692, d19, None),
        (1.7595, 0.0512, 1.8061),  # 20
        (1.2659, 0.2582, None),
        (-1.006, 0.0864, 1.788),
        (3.0168, 0.3832, 1.43875),
        (-1.328, 0.0109, None),
        (7.643, 0.4686, 1.497),  # 25
        (-1.4602, d26, None),
        (2.7022, 0.295, 1.43875),
        (-8.0474, 1.3059, None),
        (0.0, 1.4948, 1.51633),
        (0.0, 0.6475, 1.835),  # 30
        (0.0, d31, None),  # 31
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
