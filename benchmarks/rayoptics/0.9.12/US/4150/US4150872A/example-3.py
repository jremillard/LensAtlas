"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (339.08, 17.02, 1.6968),  # 1
    (998.3, 0.49, None),
    (119.16, 5.83, 1.7725),
    (57.62, 19.59, None),
    (96.47, 5.88, 1.618),  # 5
    (59.64, 11.43, None),
    (99.04, 5.83, 1.618),
    (61.02, 25.38, None),
    (178.13, 47.21, 1.80518),
    (-402.91, 14.59, None),  # 10
    (450.93, 16.0, 1.713),
    (-138.1, 0.49, None),
    (-472.6, 17.45, 1.80518),
    (141.25, 5.83, None),
    (1752.98, 5.88, 1.80518),  # 15
    (157.86, 16.09, 1.51633),
    (-91.78, 0.49, None),
    (-784.69, 13.86, 1.79952),
    (-168.85, 178.623848, None),  # 19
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
