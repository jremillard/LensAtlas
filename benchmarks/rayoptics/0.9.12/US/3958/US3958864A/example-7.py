"""Camera lens, 9 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.8408, 0.05593, 1.623),  # 1
    (0.8063, 0.35616, None),
    (-2.9938, 0.12068, 1.6441),
    (0.0, 0.16223, None),
    (0.0, 0.15518, 1.6441),  # 5
    (-2.1862, 0.00172, None),
    (0.9065, 0.06166, 1.7845),
    (0.6183, 0.3056, None),
    (0.981, 0.4884, 1.744),
    (-0.8015, 0.0863, 1.6622),  # 10
    (-2.283, 0.26028, None),
    (-0.9843, 0.0427, 1.8466),
    (1.6384, 0.06852, None),
    (-2.127, 0.096, 1.7223),
    (-0.78, 0.00355, None),  # 15
    (9.581, 0.12045, 1.772),
    (-1.26038, 1.2586, None),  # 17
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
