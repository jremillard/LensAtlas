"""Endoscope objective, 4 elements, 1 mm, f/4.2523. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it
DISTANCE = 18.8213  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0359, 1.7682),  # 1
    (0.0, 0.3227, 1.883),
    (0.8281, 0.6005, None),
    (3.8216, 1.8642, 1.67003),
    (-1.5344, 0.0896, None),  # 5
    (0.0, 0.0538, None),
    (0.0, 1.0755, 1.521),
    (0.0, 0.2151, None),
    (2.8071, 1.2727, 1.72916),
    (-1.3265, 0.4123, 1.92286),  # 10
    (-3.7374, 0.5859, None),
    (0.0, 0.5915, 1.51633),
    (0.0, 0.0179, 1.513),
    (0.0, 0.717, 1.61062),
    (0.0, 0.0, None),  # 15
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
