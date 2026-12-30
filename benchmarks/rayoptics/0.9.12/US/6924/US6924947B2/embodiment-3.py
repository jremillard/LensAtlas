"""Camera lens, 8 elements, 6.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.33  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.28, 1.0, 1.72),  # 1
    (9.134, 2.31, None),
    (53.305, 2.29, 1.7552),
    (-27.857, 0.23, None),
    (26.152, 1.0, 1.7432),  # 5
    (5.469, 1.92, None),
    (-99.554, 1.63, 1.71736),
    (52.749, 3.26, None),
    (23.367, 3.5, 1.80518),
    (-39.327, 7.22, None),  # 10
    (-39.649, 1.0, 1.80518),
    (9.237, 2.09, 1.51742),
    (-10.71, 0.2, None),
    (19.825, 1.55, 1.6968),
    (-17.353, 4.47, None),  # 15
    (0.0, 9.0, 1.51633),
    (0.0, 3.0, None),
    (0.0, 3.29, 1.51633),
    (0.0, 0.006098, None),  # 19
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
