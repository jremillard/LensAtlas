"""Projection lens, 14 elements, 28.8 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (64.353, 11.04, 1.6515969),  # 1
    (450.477, 0.2, None),
    (109.851, 4.25, 1.4969993),
    (33.228, 12.67, None),
    (-749.972, 3.049, 1.4969993),  # 5
    (38.802, 8.587, None),
    (-81.572, 2.475, 1.4969993),
    (49.162, 6.766, None),
    (-116.543, 5.728, 1.6515969),
    (-42.073, 37.978, None),  # 10
    (36.25, 5.768, 1.4874899),
    (-45.84, 0.2, None),
    (0.0, 4.025, None),
    (-30.796, 1.581, 1.5182289),
    (31.905, 1.738, None),  # 15
    (29.252, 6.684, 1.45847),
    (-29.999, 6.035, None),
    (-22.799, 1.542, 1.5182289),
    (37.427, 2.296, None),
    (41.44, 7.235, 1.4969993),  # 20
    (-33.197, 2.716, None),
    (195.326, 4.728, 1.4969993),
    (-38.297, 4.542, None),
    (-26.966, 1.932, 1.5182289),
    (33.082, 3.348, None),  # 25
    (44.832, 6.784, 1.4969993),
    (-49.125, 10.478, None),
    (51.857, 4.536, 1.4969993),
    (-449.048, 7.66, None),
    (0.0, 30.0, 1.5168),  # 30
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 1.7511, None),  # 33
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
