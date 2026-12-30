"""Camera lens, 17 elements, 5.11 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.26  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (55.538, 2.0, 1.74319),  # 1
    (27.343, 7.79, None),
    (54.534, 1.9, 1.804),
    (28.075, 7.16, None),
    (109.549, 1.8, 1.72915),  # 5
    (39.127, 7.5, None),
    (-960.816, 8.78, 1.497),
    (-34.883, 2.4, None),
    (-264.758, 19.25, 1.48749),
    (-31.924, 0.2, None),  # 10
    (-149.962, 1.7, 1.88299),
    (27.367, 4.41, None),
    (120.553, 14.71, 1.80517),
    (-19.708, 2.0, 1.7725),
    (101.355, 41.69, None),  # 15
    (39.612, 2.0, 1.72915),
    (13.903, 6.66, 1.5927),
    (1081.697, 5.4, None),
    (0.0, 6.0, None),
    (-23.835, 3.0, 1.816),  # 20
    (-70.108, 0.2, None),
    (59.437, 11.58, 1.51633),
    (-28.56, 0.12, None),
    (-134.046, 1.3, 1.88299),
    (33.259, 8.0, 1.497),  # 25
    (-38.655, 1.0, None),
    (85.162, 1.3, 1.88299),
    (27.561, 7.5, 1.48749),
    (-66.793, 0.12, None),
    (30.953, 7.0, 1.48749),  # 30
    (-105.544, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.5168),
    (0.0, 9.62, None),  # 34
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[30:-1])
print(json.dumps(out))
