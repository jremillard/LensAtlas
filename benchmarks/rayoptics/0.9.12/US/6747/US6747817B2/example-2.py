"""Macro lens, 11 elements, 51.009 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-35.941, 2.0, 1.64769),  # 1
    (-70.445, 1.4, None),
    (-910.133, 3.99, 1.7725),
    (-51.742, 0.1, None),
    (43.701, 4.34, 1.72916),  # 5
    (3929264.108, 0.1, None),
    (24.021, 2.8, 1.52249),
    (28.431, 5.16, None),
    (-861.896, 1.3, 1.59551),
    (19.55, 3.31, None),  # 10
    (0.0, 5.78, None),
    (-20.465, 1.35, 1.58144),
    (99.536, 0.91, None),
    (-257.77, 4.5, 1.497),
    (-28.944, 0.3, None),  # 15
    (53.287, 6.17, 1.7725),
    (-59.475, 0.5, None),
    (-17636653.385, 1.38, 1.51742),
    (36.329, 1.73, None),
    (96.18, 1.68, 1.76182),  # 20
    (40.845, 4.86, 1.741),
    (-53.026, 35.06, None),  # 22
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
