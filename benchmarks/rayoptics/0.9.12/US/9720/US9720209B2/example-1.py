"""Camera lens, 9 elements, 6.058 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (24.40306, 3.26, 1.5168),  # 1
    (63.05897, 0.1, None),
    (14.60638, 3.05, 1.717),
    (6.13344, 3.02, None),
    (0.0, 0.96, 1.71299),  # 5
    (7.03931, 6.19, None),
    (17.01929, 3.0, 1.79952),
    (-41.00492, 5.57, None),
    (0.0, 2.21, None),
    (-56.84401, 2.34, 1.52249),  # 10
    (-14.49878, 0.1, None),
    (60.92479, 2.98, 1.497),
    (-7.135, 0.81, 1.78472),
    (-17.42915, 0.1, None),
    (14.2705, 2.88, 1.71299),  # 15
    (-33.475, 0.85, 1.76182),
    (0.0, 2.0, None),
    (0.0, 0.5, 1.51633),
    (0.0, 7.503, None),  # 19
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[15:-1])
print(json.dumps(out))
