"""Camera lens, 11 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (345.61, 17.48, 1.6935),  # 1
    (381.0, 0.55, None),
    (202.12, 20.76, 1.64),
    (372.24, 0.55, None),
    (112.77, 8.2, 1.804),  # 5
    (51.04, 21.66, None),
    (94.28, 8.2, 1.804),
    (60.69, 11.11, None),
    (81.57, 5.46, 1.804),
    (54.67, 8.2, None),  # 10
    (115.82, 5.46, 1.804),
    (50.12, 61.12, 1.5927),
    (-74.21, 8.74, None),
    (-202.01, 37.76, 1.804),
    (-92.86, 5.46, 1.80518),  # 15
    (400.39, 3.28, None),
    (-232.64, 14.59, 1.618),
    (-75.14, 0.82, None),
    (-705.46, 15.57, 1.618),
    (-133.68, 202.144703, None),  # 20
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
