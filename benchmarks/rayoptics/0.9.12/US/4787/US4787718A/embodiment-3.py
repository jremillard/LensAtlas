"""Zoom lens, 8 elements, 36 to 68 mm, f/2.88 to 5.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (6.02, 1.3, 11.62, 8.13),
    2: (4.96, 2.35, 5.27, 21.99),
    3: (3.9, 3.42, 1.0, 39.24),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.81, 3.0, 1.62041),  # 1
        (-2284.337, 1.21, None),
        (-25.044, 1.3, 1.713),
        (30.246, d4, None),
        (51.089, 3.03, 1.71736),  # 5
        (-23.059, 0.1, None),
        (42.663, 3.39, 1.5168),
        (-16.47, 1.3, 1.80518),
        (28.516, d9, None),
        (32.458, 3.32, 1.66755),  # 10
        (-32.107, d11, None),
        (-32.53, 2.69, 1.80518),
        (-21.887, 6.45, None),
        (-16.417, 1.5, 1.7725),
        (0.0, d15, None),  # 15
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
