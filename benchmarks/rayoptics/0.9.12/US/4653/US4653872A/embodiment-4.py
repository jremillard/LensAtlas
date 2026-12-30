"""Zoom lens, 14 elements, 11.726 to 66.926 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d24
    1: (2.785, 36.733, 3.419, 14.38593),
    2: (23.156, 13.171, 6.61, 14.38625),
    3: (35.787, 3.733, 3.418, 14.38402),
}


def rows(d5, d10, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (145.12, 1.0, 1.5914),  # 1
        (38.616, 14.0, 1.4911),
        (-95.884, 0.1, None),
        (37.672, 4.5, 1.5186),
        (94.187, d5, None),  # 5
        (-86.661, 1.0, 1.4911),
        (14.605, 4.5, None),
        (-33.05, 1.2, 1.4911),
        (12.471, 2.8, 1.5914),
        (61.485, d10, None),  # 10
        (-15.79, 1.0, 1.4911),
        (-55.764, d12, None),
        (-61.301, 2.84, 1.4911),
        (-23.745, 0.1, None),
        (229.535, 7.77, 1.5014),  # 15
        (-14.609, 1.0, 1.5914),
        (-35.567, 0.09, None),
        (31.96, 4.74, 1.4911),
        (-151.061, 27.274, None),
        (38.343, 1.0, 1.5914),  # 20
        (10.013, 6.06, 1.4911),
        (-124.764, 0.09, None),
        (11.817, 2.0, 1.4911),
        (15.829, d24, None),  # 24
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
