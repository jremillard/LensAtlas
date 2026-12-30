"""Objective for an image intensifier tube, with barrel distortion, 9 elements, 100 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (84.656, 8.738, 1.788309),  # 1
    (237.497, 3.28, None),
    (0.0, 67.327, 1.805182),
    (0.0, 4.318, None),
    (0.0, 2.927, 1.5168),  # 5
    (0.0, 4.463, None),
    (-106.926, 3.615, 1.805182),
    (138.238, 8.599, None),
    (0.0, 7.201, 1.689002),
    (-103.696, 0.366, None),  # 10
    (67.01, 10.787, 1.620411),
    (304.786, 19.398, None),
    (64.84, 28.629, 1.620411),
    (-64.84, 3.659, 1.647689),
    (199.056, 17.247, None),  # 15
    (-99.945, 2.883, 1.698951),
    (195.763, 4.806, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
