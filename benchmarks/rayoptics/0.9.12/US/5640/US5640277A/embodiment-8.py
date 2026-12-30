"""Camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d16
    1: (1e10, 17.7982, 1.1978),
    2: (833.22, 6.9395, 12.0566),
}


def rows(d6, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (61.3733, 9.0, 1.59319),  # 1
        (435.9947, 0.1, None),
        (43.2731, 10.0, 1.77279),
        (75.2024, 4.8, None),
        (97.1944, 2.4, 1.71736),  # 5
        (29.6561, d6, None),
        (35.4886, 4.6, 1.80454),
        (110.6255, 1.8, None),
        (-234.4505, 2.0, 1.6727),
        (33.7538, 4.5, None),  # 10
        (0.0, 4.5, None),
        (-32.2801, 1.8, 1.6727),
        (-154.5386, 7.2, 1.84042),
        (-39.0342, 0.1, None),
        (71.6652, 3.8, 1.77279),  # 15
        (-191.3473, d16, None),
        (-450.6878, 2.0, 1.6968),
        (-301.51, 38.1177, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
