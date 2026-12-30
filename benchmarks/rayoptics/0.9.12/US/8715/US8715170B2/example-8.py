"""Endoscope objective, 5 elements, f/4.352. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.076  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.55, 1.7682),  # 1
    (0.0, 0.2, None),
    (0.0, 0.099, 1.7859),
    (0.8977, 0.2283, None),
    (3.1474, 1.3514, 1.883),  # 5
    (0.0, 0.03, None),
    (0.0, 0.3, 1.52134),
    (0.0, 0.04, None),
    (0.0, 0.6863, 1.883),
    (-1.7031, 0.5296, None),  # 10
    (19.3959, 0.8, 1.72916),
    (-1.3121, 0.7136, 1.92286),
    (-3.5198, 1.2789, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.02, 1.51),  # 15
    (0.0, 0.7, 1.61062),
    (0.0, 0.025, None),  # 17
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
