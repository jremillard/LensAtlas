"""Zoom projection lens, 15 elements, 1 to 1.8 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d11, d16, d19, d26, d31
    1: (0.7926, 0.964, 1.1542, 0.0213, 0.0213, 0.002675),
    2: (0.7016, 0.3828, 1.1378, 0.3779, 0.3533, 0.002698),
    3: (0.5806, 0.0531, 0.9389, 0.9385, 0.4423, 0.003288),
    4: (0.3894, 0.1011, 0.5166, 1.7511, 0.1952, 0.003766),
}


def rows(d8, d11, d16, d19, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (2.9084, 0.4547, 1.48749),  # 1
        (24.3227, 0.0108, None),
        (1.8843, 0.0998, 1.6516),
        (1.1391, 0.3231, None),
        (3.1828, 0.0836, 1.6779),  # 5
        (1.5195, 0.3542, None),
        (-2.7788, 0.0728, 1.80809),
        (2.7788, d8, None),
        (-5.4125, 0.0809, 1.788),
        (5.4125, 0.3663, 1.68893),  # 10
        (-2.0089, d11, None),
        (2.101, 0.2282, 1.62004),
        (149.0993, 0.0108, None),
        (1.6828, 0.062, 1.43875),
        (1.2054, 0.874, None),  # 15
        (0.0, d16, None),
        (5.1273, 0.2369, 1.43875),
        (-1.2416, 0.0809, 1.60562),
        (-1.7591, d19, None),
        (1.8161, 0.0512, 1.8061),  # 20
        (1.3077, 0.2401, None),
        (-1.0072, 0.0863, 1.804),
        (3.1439, 0.3611, 1.43875),
        (-1.2926, 0.0431, None),
        (9.0998, 0.4525, 1.497),  # 25
        (-1.4281, d26, None),
        (2.5198, 0.3002, 1.43875),
        (-10.0867, 1.2732, None),
        (0.0, 1.5268, 1.51633),
        (0.0, 0.6474, 1.835),  # 30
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
