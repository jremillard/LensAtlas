"""Zoom lens, 8 elements, 39 to 97 mm, f/3.6 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (13.62, 10.138252),
    2: (7.89, 29.094228),
    3: (3.84, 62.44394),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (30.072, 1.74, 1.6968),  # 1
        (64.653, 1.94, None),
        (-19.914, 1.41, 1.83481),
        (-104.19, 0.32, None),
        (-49.065, 7.0, 1.72342),  # 5
        (-22.868, 2.52, None),
        (31.048, 4.38, 1.51454),
        (-11.289, 2.5, 1.80518),
        (-19.137, d9, None),
        (-67.801, 3.41, 1.80518),  # 10
        (-17.895, 1.51, None),
        (-16.677, 1.63, 1.834),
        (-75.103, 2.91, None),
        (-16.113, 1.63, 1.834),
        (-65.812, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
