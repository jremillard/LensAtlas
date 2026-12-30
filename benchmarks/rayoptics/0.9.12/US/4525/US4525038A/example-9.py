"""Fisheye lens, 6 elements, 15.8572 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.79  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (42.2, 1.6, 1.62041),  # 1
    (17.7, 13.05, None),
    (87.0, 1.4, 1.713),
    (14.15, 18.56, None),
    (17.5, 1.75, 1.69981),  # 5
    (29.83, 0.7, None),
    (28.0, 2.07, 1.69981),
    (80.8, 4.85, None),
    (0.0, 1.0, 1.54),
    (0.0, 5.42, None),  # 10
    (51.0, 3.608, 1.4863),
    (-8.45, 1.3, 1.7618),
    (-17.5, 37.070713, None),  # 13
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
