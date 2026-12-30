"""Camera lens, 7 elements, 28.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d13
    1: (1e10, 2.6, 21.956961),
    2: (300.0, 2.369, 24.848961),
}


def rows(d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (17.8, 1.5, 1.58913),  # 1
        (9.3309, 3.1, None),
        (13.9124, 3.9, 1.79668),
        (-29.757, 1.1, 1.60342),
        (17.4563, d5, None),  # 5
        (0.0, 2.4, None),
        (49.4089, 3.6, 1.79668),
        (-10.5646, 1.0, 1.6727),
        (35.7839, 1.4, None),
        (-47.3829, 3.3, 1.79668),  # 10
        (-13.1267, 1.6, None),
        (-9.9212, 2.0, 1.60432),
        (-15.672, d13, None),  # 13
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
