"""Telephoto lens, 19 elements, 390 mm, f/5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (129.411, 6.119, 1.497),  # 1
    (4105.548, 0.3, None),
    (61.73, 9.074, 1.437),
    (230.361, 35.312, None),
    (48.186, 5.994, 1.437),  # 5
    (581.0, 2.0, 1.90265),
    (34.413, 2.138, None),
    (35.952, 5.925, 1.437),
    (353.395, 6.718, None),
    (70.865, 4.563, 1.66382),  # 10
    (-93.974, 1.3, 1.7859),
    (95.404, 12.499, None),
    (0.0, 3.0, None),
    (9370.67, 1.2, 1.497),
    (37.965, 21.414, None),  # 15
    (-85.435, 2.194, 1.48749),
    (-44.298, 1.5, None),
    (442.035, 2.7, 1.595509),
    (-37.068, 1.2, 1.59319),
    (43.657, 2.0, None),  # 20
    (-387.508, 1.2, 1.59349),
    (68.415, 2.0, None),
    (30.027, 6.83, 1.58144),
    (-33.765, 1.4, 1.59319),
    (639.49, 2.5, None),  # 25
    (97.03, 1.4, 1.92286),
    (20.045, 6.147, 1.62004),
    (-13075.855, 4.849, None),
    (-31.154, 1.4, 1.816),
    (42.152, 7.769, 1.738),  # 30
    (-42.051, 0.2, None),
    (45.857, 4.009, 1.60342),
    (125.0, 54.58616, None),  # 33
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
