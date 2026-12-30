"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (1.81805, 10.60697, 15.16379, 0.499931),
    2: (12.56575, 5.9402, 19.43504, 0.499798),
    3: (16.54552, 1.07619, 28.76907, 0.499526),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (104.9987, 2.5, 1.5168),  # 1
        (-98.0161, 0.1, None),
        (28.5522, 1.1, 1.7847),
        (19.4068, 4.4, 1.49782),
        (389.587, d5, None),  # 5
        (223.4423, 1.0, 1.741),
        (22.0105, 1.1, None),
        (-51.8131, 1.0, 1.741),
        (11.7594, 2.2, 1.84666),
        (122.2362, 1.2, None),  # 10
        (-16.791, 1.0, 1.741),
        (-1136.5791, d12, None),
        (0.0, 1.4, None),
        (73.3665, 2.0, 1.5168),
        (-27.239, 3.61101, None),  # 15
        (29.6447, 3.3, 1.49782),
        (-14.4744, 1.0, 1.801),
        (-61.3016, 0.1, None),
        (13.315, 2.9, 1.51742),
        (-157.6315, 1.9, None),  # 20
        (390.7053, 1.0, 1.84666),
        (27.4326, 2.0, 1.48749),
        (-78.1115, 2.7773, None),
        (106.3359, 2.0, 1.80518),
        (-15.0924, 0.4904, 1.8044),  # 25
        (15.0529, 1.4, None),
        (0.0, 1.4924, None),
        (22.199, 2.1, 1.64769),
        (-26.2091, 1.1, None),
        (-9.6432, 1.0, 1.795),  # 30
        (-22.0307, d31, None),
        (0.0, 0.5, 1.5168),
        (0.0, 4.6, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.3, None),  # 35
        (0.0, 0.7, 1.5168),
        (0.0, d37, None),  # 37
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
