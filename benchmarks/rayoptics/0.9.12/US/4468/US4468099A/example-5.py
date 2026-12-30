"""Camera lens, 11 elements, 1160 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.0, 1.48749),  # 1
    (-590.82, 1.3, None),
    (955.42, 25.0, 1.497),
    (-472.61, 17.09, None),
    (-410.14, 11.0, 1.7859),  # 5
    (2337.7, 9.5, None),
    (299.67, 22.5, 1.497),
    (2040.02, 289.47, None),
    (112.814, 11.21, 1.50137),
    (624.32, 3.99, None),  # 10
    (337.014, 4.6, 1.816),
    (78.417, 9.77, 1.50137),
    (174.397, 14.82, None),
    (228.58, 3.8, 1.6134),
    (82.253, 9.0, 1.5927),  # 15
    (255.557, 31.77, None),
    (323.832, 4.84, 1.74),
    (-1671.06, 3.5, 1.713),
    (136.9, 313.9265, None),  # 19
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
