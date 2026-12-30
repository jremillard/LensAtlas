"""Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d19
    1: (12.79, 18.97, 38.969945),
    2: (19.06, 1.46, 80.606528),
}


def rows(d6, d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (64.466, 3.9, 1.762),  # 1
        (-1507.058, 2.41, None),
        (34.043, 3.68, 1.618),
        (74.998, 1.57, None),
        (276.982, 1.5, 1.7495),  # 5
        (29.91, d6, None),
        (-25.49, 1.8, 1.71736),
        (-189.152, 9.64, 1.804),
        (-35.637, 0.15, None),
        (305.949, 4.15, 1.734),  # 10
        (-68.878, 1.0, None),
        (0.0, d12, None),
        (285.56, 2.99, 1.801),
        (-105.285, 6.08, None),
        (-95.905, 1.5, 1.883),  # 15
        (24.233, 3.0, 1.5927),
        (70.244, 6.75, None),
        (39.358, 3.2, 1.60562),
        (85.498, d19, None),  # 19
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
