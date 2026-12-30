"""Endoscope objective, 6 elements, 1.416 to 1.425 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.071  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (60.0, 0.40331, 0.22167),
    2: (30.0, 0.35779, 0.26718),
}


def rows(d2, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.0, d2, None),
        (5.3167, 0.3, 1.65222),
        (0.7611, 0.43, None),
        (-7.7094, 0.4, 1.97189),  # 5
        (-3.0652, 0.5227, None),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.523),
        (0.0, 0.03, None),
        (-24.9434, 0.35, 1.88815),  # 10
        (-1.5629, d11, None),
        (-6.8273, 1.1754, 1.65425),
        (-1.0062, 0.4, 1.93429),
        (-2.49, 0.08, None),
        (5.9471, 0.6, 1.59143),  # 15
        (0.0, 0.8, 1.51825),
        (0.0, 1.3, 1.51825),
        (0.0, 0.02, 1.5119),
        (0.0, 0.4, 1.6135),  # 19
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
