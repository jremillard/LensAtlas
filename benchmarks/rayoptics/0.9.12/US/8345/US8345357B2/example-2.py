"""Projection lens, 14 elements, 28.8 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (65.15, 10.902, 1.6515969),  # 1
    (451.927, 0.2, None),
    (100.947, 4.553, 1.4969993),
    (34.292, 11.954, None),
    (-2030.126, 3.044, 1.4969993),  # 5
    (33.845, 9.203, None),
    (-81.997, 2.449, 1.4969993),
    (49.841, 6.578, None),
    (-121.807, 5.742, 1.6515969),
    (-42.042, 36.852, None),  # 10
    (36.014, 5.428, 1.45847),
    (-43.472, 0.2, None),
    (0.0, 3.968, None),
    (-31.205, 1.574, 1.5182289),
    (31.884, 1.717, None),  # 15
    (29.048, 6.601, 1.45847),
    (-31.093, 6.181, None),
    (-22.62, 1.55, 1.5182289),
    (39.739, 2.297, None),
    (44.319, 7.292, 1.4969993),  # 20
    (-31.951, 2.983, None),
    (149.24, 5.021, 1.4969993),
    (-38.008, 4.586, None),
    (-26.818, 1.947, 1.5182289),
    (33.329, 3.221, None),  # 25
    (43.691, 6.795, 1.4969993),
    (-50.901, 11.275, None),
    (51.07, 4.442, 1.4969993),
    (-802.672, 7.66, None),
    (0.0, 30.0, 1.5168),  # 30
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 1.7878, None),  # 33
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
