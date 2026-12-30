"""Zoom lens, 12 elements, 82.2 to 233.6 mm, f/4.69 to 6.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d23
    1: (3.3, 22.35, 20.13, 29.185798),
    2: (26.71, 6.417, 8.855, 51.280345),
    3: (38.554, 1.036, 0.874, 69.329842),
}


def rows(d5, d11, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (106.492, 1.7, 1.61293),  # 1
        (50.42, 6.46, 1.4931),
        (-246.009, 0.1, None),
        (49.684, 3.82, 1.4931),
        (239.154, d5, None),  # 5
        (-61.101, 1.83, 1.713),
        (48.903, 4.0, None),
        (59.747, 1.215, 1.51728),
        (30.253, 1.0, None),
        (37.07, 2.75, 1.67339),  # 10
        (-570.337, d11, None),
        (0.0, 1.38, None),
        (75.177, 1.3, 1.84666),
        (25.91, 2.46, None),
        (49.949, 2.84, 1.5168),  # 15
        (-80.657, 0.4, None),
        (31.812, 4.55, 1.5168),
        (-37.178, d18, None),
        (183.147, 1.08, 1.713),
        (23.293, 1.54, None),  # 20
        (-137.477, 3.48, 1.67339),
        (-17.437, 1.13, 1.7545),
        (0.0, d23, None),  # 23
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
