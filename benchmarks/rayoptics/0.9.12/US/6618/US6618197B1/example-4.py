"""Telephoto lens, 14 elements, 392.827 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (147.271, 9.0, 1.497),  # 1
    (-257.073, 1.0, None),
    (132.92, 6.2, 1.48749),
    (1729.109, 2.5, None),
    (-374.465, 3.7, 1.8061),  # 5
    (217.881, 52.5, None),
    (73.568, 6.0, 1.497),
    (368.905, 0.3, None),
    (60.726, 3.5, 1.60311),
    (47.463, 27.5, None),  # 10
    (288.244, 2.6, 1.80518),
    (-495.014, 2.0, 1.6968),
    (81.933, 35.0, None),
    (56.687, 1.7, 1.84666),
    (32.492, 6.0, 1.51742),  # 15
    (-497.199, 7.0, None),
    (83.429, 3.5, 1.84666),
    (-117.934, 1.5, 1.6968),
    (32.158, 4.7, None),
    (-60.919, 1.5, 1.7725),  # 20
    (155.422, 2.0, None),
    (64.259, 8.5, 1.6968),
    (-34.613, 1.8, 1.834),
    (-81.893, 109.787706, None),  # 24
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
