"""Camera lens, 8 elements, 6.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.33  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (17.677, 1.0, 1.72342),  # 1
    (9.258, 2.26, None),
    (50.599, 2.26, 1.7552),
    (-30.512, 0.25, None),
    (23.349, 1.0, 1.7725),  # 5
    (5.547, 1.88, None),
    (-110.987, 1.54, 1.72825),
    (38.181, 3.24, None),
    (20.654, 3.5, 1.80518),
    (-41.44, 7.78, None),  # 10
    (-36.852, 1.0, 1.80518),
    (9.409, 2.05, 1.51742),
    (-10.706, 0.2, None),
    (17.971, 1.54, 1.6968),
    (-18.362, 4.2, None),  # 15
    (0.0, 9.0, 1.51633),
    (0.0, 3.0, None),
    (0.0, 3.29, 1.51633),
    (0.0, 0.001961, None),  # 19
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[14:-1])
print(json.dumps(out))
