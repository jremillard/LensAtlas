"""Zoom lens, 15 elements, 71.558 to 285 mm, f/4.03 to 5.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d24, d28
    1: (3.31848, 3.14532, 50.38037, 22.26586, 40.309),
    2: (68.43003, 7.71942, 2.41525, 0.54533, 92.243),
}


def rows(d5, d9, d13, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (216.6359, 2.2, 1.80384),  # 1
        (90.2075, 6.8, 1.49782),
        (-566.1523, 0.4, None),
        (95.2785, 5.8, 1.5168),
        (-2489.0437, d5, None),  # 5
        (-179.9006, 1.7, 1.79631),
        (45.5568, 2.5, None),
        (36.4997, 4.6, 1.71736),
        (161.4648, d9, None),
        (-61.5064, 1.5, 1.79631),  # 10
        (53.1262, 0.9, None),
        (68.6631, 4.4, 1.71736),
        (-101.7493, d13, None),
        (0.0, 1.5, None),
        (64.1363, 2.0, 1.80384),  # 15
        (32.0804, 4.0, 1.6172),
        (-2109.5909, 0.8, None),
        (122.3555, 5.5, 1.64),
        (-49.3323, 1.0, None),
        (-48.7159, 1.5, 1.86994),  # 20
        (-141.6553, 0.8, None),
        (93.7199, 4.5, 1.622801),
        (-38.9518, 1.5, 1.80384),
        (-107.3677, d24, None),
        (187.3634, 3.0, 1.69911),  # 25
        (-71.4122, 3.6, None),
        (-65.2769, 1.5, 1.772789),
        (32.7254, d28, None),  # 28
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
print(json.dumps(out))
