"""Camera lens, 13 elements, 17.34 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.87  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (38.166, 2.3, 1.804),  # 1
    (20.917, 6.27, None),
    (44.249, 2.2, 1.804),
    (22.445, 7.87, None),
    (44.082, 6.21, 1.834),  # 5
    (-92.683, 0.1, None),
    (29.496, 1.5, 1.62),
    (11.914, 3.51, None),
    (101.696, 1.2, 1.804),
    (15.113, 13.2, 1.487),  # 10
    (-15.113, 1.51, None),
    (-20.223, 1.2, 1.64),
    (11.526, 4.4, 1.62),
    (-46.994, 1.5, None),
    (21.805, 7.24, 1.613),  # 15
    (-49.501, 4.77, 1.805),
    (33.405, 2.0, None),
    (-186.36, 1.2, 1.805),
    (23.403, 5.06, 1.569),
    (-19.553, 0.1, None),  # 20
    (674.33, 2.86, 1.804),
    (-42.191, 39.6, None),  # 22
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
out["bf"] = focus(lens)
print(json.dumps(out))
