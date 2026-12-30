"""Endoscope objective, 10 elements, 1 to 0.935 mm, f/9.17 to 12.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.047  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (13.661, 0.748, 0.643),
    2: (1.801, 0.678, 0.714),
}


def rows(d7, d9):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.354, 1.88299),  # 1
        (1.101, 0.579, None),
        (0.0, 0.304, 2.001),
        (0.0, 0.364, None),
        (-4.092, 0.486, 1.79887),  # 5
        (-1.372, 0.822, 1.43875),
        (-1.58, d7, None),
        (-1.857, 0.415, 1.755),
        (1.967, d9, None),
        (0.0, 0.068, None),  # 10
        (1.006, 0.618, 1.57968),
        (-0.674, 0.253, 1.90094),
        (-3.002, 0.81, None),
        (3.268, 0.921, 1.43875),
        (-7.612, 0.101, None),  # 15
        (2.003, 0.78, 1.43875),
        (-1.037, 0.354, 1.95227),
        (-2.703, 1.255, None),
        (0.0, 1.619, 1.88299),
        (0.0, 1.619, 1.88299),  # 20
        (0.0, 0.405, 1.47144),  # 21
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
