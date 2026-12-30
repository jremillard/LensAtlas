"""Endoscope objective that looks backwards, 7 elements, 0.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.015  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.762, 0.25, 2.17),  # 1
    (0.625, 0.29, None),
    (4.745, 0.25, 2.0033),
    (0.427, 0.5, None),
    (0.0, 0.4, None),  # 5
    (-1.131, 0.5, 1.883),
    (-1.041, 0.05, None),
    (0.0, 0.65, 1.64769),
    (-1.425, 0.05, None),
    (0.0, 0.6, 1.518),  # 10
    (0.0, 0.05, None),
    (1.8, 0.88, 1.72916),
    (-1.122, 0.3, 1.92286),
    (1.122, 0.6, 1.883),
    (13.117, 0.24, None),  # 15
    (0.0, 0.5, 1.51633),
    (0.0, 0.01, 1.51),
    (0.0, 0.5, 1.51633),  # 18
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
