"""Telephoto lens, 10 elements, 105 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11
    1: (1e10, 15.15181, 6.15144),
    2: (254.62, 21.84721, 32.39224),
}


def rows(d6, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (74.523, 5.0, 1.77279),  # 1
        (-1424.01, 0.15, None),
        (28.645, 5.0, 1.72),
        (52.701, 2.0, None),
        (87.012, 2.0, 1.7495),  # 5
        (24.5736, d6, None),
        (-32.529, 2.0, 1.68893),
        (344.855, 10.5, 1.7335),
        (-41.801, 3.0, None),
        (178.019, 5.0, 1.6935),  # 10
        (-91.1694, d11, None),
        (-199.138, 4.0, 1.62588),
        (-55.691, 2.0, None),
        (-114.236, 1.8, 1.79668),
        (50.871, 1.8, None),  # 15
        (47.213, 6.0, 1.62588),
        (-234.314, 4.6, None),
        (-38.374, 2.0, 1.80454),
        (-76.9281, 43.746477, None),  # 19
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
