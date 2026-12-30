"""Fisheye lens, 11 elements, 1 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (28.772, 1.4, 1.80153),  # 1
    (10.153, 4.05, None),
    (27.858, 1.12, 1.7448),
    (7.496, 4.67, None),
    (-784.15, 0.98, 1.7244),  # 5
    (8.983, 3.21, None),
    (13.228, 1.95, 1.8325),
    (-22.319, 0.09, None),
    (43.491, 0.79, 1.65715),
    (6.516, 10.1, None),  # 10
    (11.664, 0.59, 1.7896),
    (4.526, 0.4, None),
    (10.488, 1.29, 1.76798),
    (0.0, 1.07, None),
    (0.0, 2.54, None),  # 15
    (8.37, 2.01, 1.48944),
    (-8.165, 0.09, None),
    (-589.324, 0.59, 1.89999),
    (6.659, 0.41, None),
    (13.773, 2.35, 1.52858),  # 20
    (-9.534, 0.08, None),
    (7.585, 2.12, 1.61993),
    (-29.097, 0.0, None),
    (0.0, 1.75, 1.5168),
    (0.0, 5.630423, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[22:-1])
print(json.dumps(out))
