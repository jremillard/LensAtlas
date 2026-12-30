"""Camera lens, 13 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.284, 0.196, 1.6172),  # 1
    (8.018, 0.005, None),
    (2.026, 0.093, 1.79877),
    (0.98, 0.108, None),
    (1.181, 0.078, 1.79877),  # 5
    (0.858, 0.184, None),
    (1.934, 0.088, 1.74443),
    (1.121, 0.187, None),
    (271.649, 0.074, 1.79877),
    (1.074, 0.882, 1.58144),  # 10
    (-2.589, 0.005, None),
    (1.412, 0.064, 1.6968),
    (0.926, 0.103, None),
    (1.076, 0.309, 1.60562),
    (-10.455, 0.103, None),  # 15
    (-49.02, 0.24, 1.75692),
    (-1.287, 0.093, None),
    (-1.065, 0.534, 1.713),
    (-0.94, 0.039, 1.80518),
    (2.428, 0.078, None),  # 20
    (-11.176, 0.167, 1.713),
    (-1.181, 0.005, None),
    (6.029, 0.176, 1.60311),
    (-2.194, 1.931, None),  # 24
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
