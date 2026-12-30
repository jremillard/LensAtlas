"""Camera lens, 9 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (240.942, 17.176, 1.48749),  # 1
    (1588.299, 0.407, None),
    (159.816, 6.517, 1.64769),
    (57.344, 21.668, None),
    (263.03, 11.201, 1.48749),  # 5
    (63.681, 37.92, None),
    (121.978, 24.784, 1.80518),
    (-440.173, 17.208, None),
    (-140.681, 10.789, 1.7495),
    (-108.053, 0.815, None),  # 10
    (648.752, 34.213, 1.497),
    (-67.909, 6.11, 1.80518),
    (187.68, 7.596, None),
    (-311.316, 14.256, 1.691),
    (-87.207, 0.815, None),  # 15
    (437.526, 14.256, 1.691),
    (-189.904, 154.283219, None),  # 17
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
