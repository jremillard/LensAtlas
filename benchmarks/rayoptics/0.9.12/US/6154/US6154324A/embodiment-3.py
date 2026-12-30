"""Macro lens, 9 elements, 123.03 to 108.05 mm, f/4 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d11, d17
    1: (1e10, 1.5, 2.5, 76.022973),
    2: (172.83, 19.6, 39.3, 90.02796),
}


def rows(d10, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (63.621, 5.97, 1.7859),  # 1
        (153.735, 4.86, None),
        (32.213, 6.43, 1.618),
        (60.988, 2.1, 1.54072),
        (20.382, 17.18, None),  # 5
        (-1199.234, 3.6, 1.48749),
        (-45.774, 3.4, None),
        (-24.451, 3.72, 1.64769),
        (-510.512, 8.03, 1.734),
        (-28.532, d10, None),  # 10
        (0.0, d11, None),
        (290.697, 2.1, 1.77541),
        (64.359, 2.12, None),
        (251.965, 2.3, 1.68809),
        (91.422, 15.54, None),  # 15
        (97.418, 5.0, 1.78913),
        (-418.865, d17, None),  # 17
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
