"""Projection lens, 11 elements, 49.86 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (136.783, 8.1, 1.51825),  # 1
    (961.173, 5.18, None),
    (69.975, 6.0, 1.51825),
    (27.036, 8.97, None),
    (121.495, 2.21, 1.52555),  # 5
    (29.715, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 35.89, None),  # 15
    (-68.864, 2.66, 1.61075),
    (275.832, 6.11, None),
    (-1075.96, 10.52, 1.68083),
    (-88.713, 0.25, None),
    (128.275, 10.01, 1.7762),  # 20
    (-276.533, 4.7, None),
    (0.0, 41.1, 1.51825),
    (0.0, 0.04451767, None),  # 23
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
