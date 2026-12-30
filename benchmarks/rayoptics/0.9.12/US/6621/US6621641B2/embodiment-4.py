"""Camera lens, 9 elements, 16.67 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (47.23, 4.99, 1.80393),  # 1
    (844.76, 1.1, None),
    (22.27, 1.74, 1.45262),
    (14.03, 8.63, None),
    (-35.15, 2.66, 1.55339),  # 5
    (14.72, 21.52, None),
    (0.0, 10.14, None),
    (107.85, 6.99, 1.53553),
    (-30.71, 0.68, None),
    (-81.02, 3.1, 1.83957),  # 10
    (34.57, 8.43, 1.497),
    (-40.02, 0.33, None),
    (119.54, 8.59, 1.603),
    (-27.04, 2.75, 1.84472),
    (-60.74, 0.23, None),  # 15
    (36.26, 6.88, 1.43425),
    (-80.64, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.51633),
    (0.0, 6.931044, None),  # 20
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
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
