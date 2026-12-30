"""Endoscope objective, 5 elements, f/4.350. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.076  # no value depends on it
DISTANCE = 36.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.45, 1.7682),  # 1
    (0.0, 0.03, None),
    (0.0, 0.3, 1.51742),
    (0.977, 0.36, None),
    (3.301, 0.65, 1.883),  # 5
    (0.0, 0.03, None),
    (0.0, 0.3, 1.52113),
    (0.0, 0.12, None),
    (-2.744, 0.93, 1.883),
    (-1.462, 0.08, None),  # 10
    (4.021, 1.24, 1.72916),
    (-1.686, 0.3, 1.92286),
    (-7.128, 0.895, None),
    (0.0, 0.5, 1.51633),
    (0.0, 0.02, 1.51),  # 15
    (0.0, 0.7, 1.61062),
    (0.0, 0.0214, None),  # 17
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
