"""Telephoto lens, 15 elements, 390.06 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (251.287, 16.4, 1.48749),  # 1
    (-569.439, 47.74, None),
    (134.398, 21.28, 1.43387),
    (-239.479, 0.24, None),
    (-237.555, 4.0, 1.6134),  # 5
    (178.77, 17.18, None),
    (76.688, 14.2, 1.43387),
    (318.525, 1.03, None),
    (60.263, 6.0, 1.51633),
    (47.352, 22.04, None),  # 10
    (-1630.821, 4.0, 1.92286),
    (-301.81, 3.2, 1.65412),
    (149.471, 45.57, None),
    (0.0, 8.36, None),
    (327.772, 2.18, 1.72047),  # 15
    (40.638, 10.87, 1.72916),
    (-927.465, 10.02, None),
    (103.249, 5.93, 1.84666),
    (-133.81, 1.71, 1.713),
    (45.777, 5.62, None),  # 20
    (-155.221, 1.67, 1.883),
    (121.068, 6.32, None),
    (137.098, 3.35, 1.7495),
    (-256.865, 5.53, None),
    (85.03, 7.34, 1.65412),  # 25
    (-133.787, 2.0, 1.92286),
    (-3193.452, 21.53, None),
    (0.0, 2.2, 1.51633),
    (0.0, 67.583365, None),  # 29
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
