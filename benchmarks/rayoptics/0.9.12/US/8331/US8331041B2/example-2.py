"""Endoscope objective that looks backwards, 7 elements, 0.59 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.03  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.302, 0.5, 2.17),  # 1
    (1.25, 0.5, None),
    (8.761, 0.35, 1.883),
    (0.65, 1.36, None),
    (0.0, 0.29, None),  # 5
    (0.0, 0.62, 1.62328),
    (-2.008, 0.03, None),
    (0.0, 0.61, 1.48749),
    (-2.062, 0.15, None),
    (0.0, 0.3, 1.518),  # 10
    (0.0, 0.04, None),
    (2.489, 1.6, 1.58913),
    (-1.253, 0.4, 1.92286),
    (4.325, 0.65, 1.74397),
    (-4.034, 0.57, None),  # 15
    (0.0, 0.03, None),
    (0.0, 0.75, 1.51633),
    (0.0, 0.01, 1.51),
    (0.0, 0.4, 1.61061),  # 19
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
