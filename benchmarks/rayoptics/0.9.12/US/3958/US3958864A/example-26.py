"""Camera lens, 9 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.67255, 0.057943, 1.60361),  # 1
    (0.67067, 0.365043, None),
    (-1.64866, 0.148721, 1.62004),
    (-1.32856, 0.042492, None),
    (2.13602, 0.049252, 1.744),  # 5
    (0.66107, 0.303236, None),
    (1.22743, 0.083052, 1.744),
    (-66.53817, 0.090778, None),
    (1.03274, 0.461615, 1.6779),
    (-1.23632, 0.094641, None),  # 10
    (-0.80282, 0.066635, 1.48749),
    (0.99622, 0.048286, None),
    (-8.26213, 0.036697, 1.80518),
    (0.66586, 0.129407, 1.51009),
    (-0.75255, 0.001931, None),  # 15
    (-32.41925, 0.065669, 1.6779),
    (-1.42766, 1.3481, None),  # 17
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
