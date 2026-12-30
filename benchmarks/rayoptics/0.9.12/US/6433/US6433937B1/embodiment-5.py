"""Endoscope objective, 6 elements, 1 to 1.232 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d2, d7, d12
    1: (8.156, 1.3374, 0.1917, 0.0),
    2: (0.816, 0.7305, 0.7986, 0.0),
}


def rows(d2, d7, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3293, 1.883),  # 1
        (1.1762, d2, None),
        (1.9023, 0.3961, 1.762),
        (-3.652, 0.4473, None),
        (0.0, 0.3359, None),  # 5
        (6.2917, 0.7524, 1.755),
        (-1.1695, d7, None),
        (-0.7799, 0.2447, 1.755),
        (-6.3073, 0.4078, 1.883),
        (-1.8595, 0.4078, None),  # 10
        (4.0782, 1.08, 1.757),
        (0.0, d12, None),  # 12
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
