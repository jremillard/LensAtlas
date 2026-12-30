"""Camera lens, 14 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.431, 0.27, 1.50137),  # 1
    (10.292, 0.005, None),
    (2.02, 0.074, 1.78797),
    (0.897, 0.181, None),
    (1.313, 0.074, 1.78797),  # 5
    (0.875, 0.172, None),
    (1.792, 0.074, 1.74629),
    (1.141, 0.196, None),
    (-6.042, 0.064, 1.80218),
    (4.337, 0.191, 1.59507),  # 10
    (-2.637, 0.017, None),
    (17.304, 0.696, 1.7552),
    (-8.824, 0.005, None),
    (2.127, 0.054, 1.6968),
    (1.147, 0.103, None),  # 15
    (1.137, 0.333, 1.6223),
    (-1.985, 0.142, None),
    (-3.824, 0.123, 1.72342),
    (-1.261, 0.083, None),
    (-0.94, 0.431, 1.713),  # 20
    (-0.9, 0.162, 1.79504),
    (2.463, 0.076, None),
    (-8.761, 0.186, 1.76684),
    (-1.191, 0.005, None),
    (3.152, 0.228, 1.50032),  # 25
    (-2.279, 1.853, None),  # 26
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
