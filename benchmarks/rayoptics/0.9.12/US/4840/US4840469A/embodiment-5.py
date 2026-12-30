"""Zoom lens, 12 elements, 71.5 to 205 mm, f/4.1 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.586, 17.3, 42.725),
    2: (25.921, 11.136, 47.511),
    3: (37.783, 1.853, 70.89),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (118.31, 2.3, 1.80458),  # 1
        (63.79, 6.0, 1.5168),
        (1325.679, 0.1, None),
        (95.278, 5.4, 1.5168),
        (-298.179, d5, None),  # 5
        (-155.511, 1.2, 1.6516),
        (20.55, 3.4, 1.86074),
        (36.637, 4.2, None),
        (-34.912, 1.2, 1.6516),
        (2426.367, d10, None),  # 10
        (115.89, 3.5, 1.5186),
        (-84.561, 0.2, None),
        (50.935, 4.3, 1.48749),
        (-88.68, 0.8, None),
        (38.863, 5.2, 1.5168),  # 15
        (-54.825, 1.4, 1.7847),
        (145.469, 39.8, None),
        (-19.312, 2.1, 1.77279),
        (-32.084, 0.2, None),
        (-701.705, 2.8, 1.74077),  # 20
        (-64.629, d21, None),  # 21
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
