"""Studio camera lens, wide angle, 13 elements, 26.924 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20, d22
    1: (8.4582, 3.56616, 3.67792),
    2: (6.74878, 4.31546, 4.63804),
}


def rows(d14, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (544.73094, 16.51, 1.548),  # 1
        (69.27596, 19.32686, None),
        (180.52796, 8.89, 1.734),
        (68.79844, 7.66064, None),
        (322.33108, 8.89, 1.734),  # 5
        (84.79282, 22.94128, None),
        (-164.21862, 6.74878, 1.717),
        (59.51728, 33.3756, 1.691),
        (-95.35668, 7.19328, None),
        (116.8527, 20.3962, 1.689),  # 10
        (-151.53894, 0.508, None),
        (49.79924, 7.62, 1.487),
        (34.94024, 77.79004, None),
        (0.0, d14, None),
        (92.95892, 4.04876, 1.653),  # 15
        (35.32886, 2.62382, None),
        (389.98906, 7.29742, 1.487),
        (-18.72234, 4.04876, 1.653),
        (37.62756, 12.7, 1.691),
        (-44.11472, d20, None),  # 20
        (152.35174, 11.557, 1.62),
        (-59.87288, d22, None),
        (0.0, 38.1, 1.517),
        (0.0, 25.4, None),  # 24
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
