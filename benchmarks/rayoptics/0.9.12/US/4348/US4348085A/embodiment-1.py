"""Camera lens, 15 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.431, 0.27, 1.50137),  # 1
    (10.292, 0.005, None),
    (2.005, 0.074, 1.78797),
    (0.897, 0.181, None),
    (1.313, 0.074, 1.78797),  # 5
    (0.875, 0.172, None),
    (1.792, 0.074, 1.7481),
    (1.141, 0.196, None),
    (-6.042, 0.064, 1.80411),
    (3.5, 0.191, 1.59507),  # 10
    (-2.714, 0.005, None),
    (7.37, 0.382, 1.75692),
    (-3.922, 0.282, 1.7481),
    (-36.208, 0.005, None),
    (2.208, 0.054, 1.6968),  # 15
    (1.137, 0.108, None),
    (1.127, 0.333, 1.6228),
    (-1.843, 0.181, None),
    (-3.824, 0.157, 1.72342),
    (-1.172, 0.075, None),  # 20
    (-0.877, 0.346, 1.713),
    (-0.809, 0.228, 1.79504),
    (2.76, 0.076, None),
    (-8.761, 0.186, 1.79668),
    (-1.186, 0.005, None),  # 25
    (3.257, 0.221, 1.50032),
    (-2.499, 1.843176, None),  # 27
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
