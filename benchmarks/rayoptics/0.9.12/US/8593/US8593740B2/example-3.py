"""Camera lens, 11 elements, 50.69 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (47.215, 9.99, 1.83481),  # 1
    (27.409, 4.46, None),
    (69.14, 3.37, 1.84666),
    (23.853, 9.31, None),
    (90.753, 9.99, 1.762),  # 5
    (-41.981, 10.0, 1.48749),
    (36.067, 10.0, 1.757),
    (107.35, 1.61, None),
    (-51.859, 3.94, 1.62041),
    (-28.544, 10.3, None),  # 10
    (0.0, 7.68, None),
    (30.634, 5.0, 1.84666),
    (41.579, 6.73, None),
    (-365.39, 1.29, 1.7552),
    (25.245, 12.8, 1.497),  # 15
    (-18.678, 1.59, 1.6935),
    (-41.375, 0.2, None),
    (-117.41, 3.2, 1.83481),
    (-54.649, 61.431474, None),  # 19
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
