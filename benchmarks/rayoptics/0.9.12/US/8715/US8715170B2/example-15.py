"""Endoscope objective, 5 elements, f/4.364. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.083  # no value depends on it
DISTANCE = 33.1  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1495, 1.697),  # 1
    (1.0562, 0.1133, None),
    (2.0536, 1.0627, 1.883),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.52134),  # 5
    (0.0, 0.11, None),
    (-2.7391, 0.9909, 1.883),
    (-1.7748, 0.1, None),
    (3.6884, 0.8, 1.72916),
    (-1.837, 0.15, 1.92286),  # 10
    (-4.6767, 1.4336, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.02, 1.51),
    (0.0, 0.7, 1.61062),
    (0.0, 0.0262, None),  # 15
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
