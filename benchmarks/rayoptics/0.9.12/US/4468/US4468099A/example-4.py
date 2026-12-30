"""Telephoto lens, 11 elements, 1000 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 12.94, 1.48749),  # 1
    (-519.688, 1.12, None),
    (811.016, 21.57, 1.497),
    (-398.26, 13.0, None),
    (-353.862, 9.49, 1.7859),  # 5
    (1949.199, 5.69, None),
    (260.94, 19.41, 1.497),
    (1790.102, 248.53, None),
    (106.726, 8.74, 1.51118),
    (465.894, 3.4, None),  # 10
    (268.955, 3.97, 1.816),
    (72.264, 8.77, 1.50137),
    (194.506, 14.74, None),
    (204.238, 3.28, 1.6134),
    (75.801, 6.63, 1.5927),  # 15
    (178.096, 29.51, None),
    (279.654, 4.17, 1.74),
    (-1790.102, 3.02, 1.713),
    (120.436, 275.147198, None),  # 19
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
