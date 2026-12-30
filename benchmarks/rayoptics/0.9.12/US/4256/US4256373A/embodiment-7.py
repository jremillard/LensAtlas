"""Fisheye lens, 8 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.1794, 0.1308, 1.713),  # 1
    (0.6823, 0.5753, None),
    (3.428, 0.0981, 1.62041),
    (0.784, 0.2162, None),
    (0.9605, 0.346, 1.66892),  # 5
    (-2.6786, 0.0432, None),
    (-1.5868, 0.0618, 1.6935),
    (0.7823, 0.2471, 1.66755),
    (-3.4689, 0.0309, None),
    (0.0, 0.0927, 1.5186),  # 10
    (0.0, 0.1853, None),
    (-52.857, 0.2101, 1.497),
    (-1.138, 0.0062, None),
    (6.6122, 0.3089, 1.48749),
    (-0.635, 0.0618, 1.80518),  # 15
    (-1.2749, 2.240512, None),  # 16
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
