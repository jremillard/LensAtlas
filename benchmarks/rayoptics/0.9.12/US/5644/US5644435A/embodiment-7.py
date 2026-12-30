"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3720.6, 42.77, 191.1517),
    2: (3719.6, 17.68, 226.9702),
    3: (3718.6, 2.0, 263.5114),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (84.95091, 3.8, 1.806),  # 1
        (46.71, 6.54, None),
        (76.17801, 3.8, 1.806),
        (63.1413, 12.07, None),
        (-170.3138, 3.8, 1.713),  # 5
        (165.03217, 0.3, None),
        (81.14941, 8.0, 1.719396),
        (-2447.83496, d8, None),
        (170.76007, 6.0, 1.650846),
        (-341.42588, 0.3, None),  # 10
        (78.30954, 5.0, 1.550768),
        (251.11868, 19.53, None),
        (0.0, 5.02, None),
        (-67.60575, 3.8, 1.793252),
        (132.56695, 5.9, None),  # 15
        (-139.05902, 7.07, 1.62),
        (-76.64631, 0.3, None),
        (549.48221, 8.0, 1.675587),
        (-66.20626, d19, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
