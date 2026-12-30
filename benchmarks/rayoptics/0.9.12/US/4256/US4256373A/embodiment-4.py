"""Fisheye lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.4152, 0.1308, 1.713),  # 1
    (0.7993, 0.5754, None),
    (2.3789, 0.0981, 1.618),
    (0.7901, 0.3269, None),
    (1.2916, 0.425, 1.59551),  # 5
    (-0.746, 0.0981, 1.618),
    (-7.6734, 0.1961, None),
    (0.0, 0.0915, 1.5186),
    (0.0, 0.1961, None),
    (-3.5297, 0.0654, 1.71736),  # 10
    (1.1708, 0.1308, 1.62041),
    (-1.7175, 0.0065, None),
    (-23.998, 0.1635, 1.62041),
    (-1.7042, 0.0065, None),
    (28.172, 0.2615, 1.48749),  # 15
    (-0.9918, 0.0654, 1.80518),
    (-1.6757, 2.376285, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
