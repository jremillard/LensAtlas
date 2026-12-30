"""Endoscope objective, 6 elements, 1 to 1.096 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d2, d8, d12
    1: (8.004, 1.756, 0.1945, 0.0),
    2: (0.8, 1.1615, 0.8315, 0.0),
}


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3232, 1.883),  # 1
        (1.0879, d2, None),
        (1.8643, 0.3887, 1.762),
        (-3.6291, 0.439, None),
        (0.0, 0.381, None),  # 5
        (2.4647, 0.2014, 1.84666),
        (0.9172, 0.6585, 1.51633),
        (-0.8866, d8, None),
        (-0.8937, 0.2593, 1.51633),
        (-498.8448, 0.4802, None),  # 10
        (3.2015, 1.1, 1.757),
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
