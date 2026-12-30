"""Camera lens, 7 elements, 28.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (1e10, 1.65, 20.490914),
    2: (252.3, 1.545, 24.009914),
}


def rows(d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (12.5065, 1.5, 1.53172),  # 1
        (8.7834, 3.45, None),
        (12.5521, 3.95, 1.84042),
        (-1626.48, 1.0, 1.64831),
        (12.6942, d5, None),  # 5
        (0.0, 2.35, None),
        (45.2763, 2.5, 1.80411),
        (-13.7592, 1.0, 1.6727),
        (56.7133, 1.15, None),
        (-25.5838, 2.95, 1.79668),  # 10
        (-10.3313, 0.8, None),
        (-8.8304, 1.5, 1.58144),
        (-16.1578, d13, None),  # 13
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
