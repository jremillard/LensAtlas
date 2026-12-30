"""Camera lens, 11 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.0097, 0.185, 1.6968),  # 1
    (9.5238, 0.0039, None),
    (1.7392, 0.0818, 1.618),
    (0.5583, 0.2531, None),
    (1.7119, 0.06, 1.61762),  # 5
    (0.634, 0.1404, None),
    (12.2941, 0.2032, 1.76182),
    (-5.2168, 0.005, None),
    (1.1673, 0.0633, 1.7745),
    (0.6587, 0.1039, None),  # 10
    (0.899, 0.2999, 1.70154),
    (-29.7442, 0.02, None),
    (4.6607, 0.1064, 1.5725),
    (-2.5614, 0.1535, None),
    (7.1921, 0.0678, 1.80518),  # 15
    (1.1202, 0.0807, None),
    (92.2509, 0.1231, 1.618),
    (-0.8883, 0.0039, None),
    (-4.7371, 0.05, 1.7995),
    (1.7013, 0.2, 1.60311),  # 20
    (-0.9916, 1.75, None),  # 21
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
