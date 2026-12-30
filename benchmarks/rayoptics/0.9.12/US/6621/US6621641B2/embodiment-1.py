"""Camera lens, 9 elements, 15.71 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.79  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (48.79, 5.14, 1.83356),  # 1
    (824.74, 0.83, None),
    (22.6, 2.04, 1.49506),
    (14.78, 8.29, None),
    (-44.7, 1.91, 1.64664),  # 5
    (18.09, 33.03, None),
    (0.0, 19.52, None),
    (69.68, 6.35, 1.57111),
    (-50.52, 0.45, None),
    (-12266.88, 2.1, 1.84481),  # 10
    (31.44, 8.25, 1.497),
    (-71.0, 0.27, None),
    (106.73, 8.27, 1.603),
    (-26.88, 2.07, 1.83741),
    (-108.56, 0.29, None),  # 15
    (40.03, 7.07, 1.43425),
    (-70.23, 0.0, None),
    (0.0, 33.0, 1.60859),
    (0.0, 13.2, 1.51633),
    (0.0, 8.572649, None),  # 20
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
# From surface 17, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[16:-1])
print(json.dumps(out))
