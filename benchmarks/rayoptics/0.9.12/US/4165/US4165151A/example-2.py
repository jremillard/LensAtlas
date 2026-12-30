"""Catadioptric telephoto lens with a small mirror, by Canon. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (111.596, 1.6, 1.51633),  # 1
    (-395.3, 18.595, None),
    (-39.272, 1.6, 1.51633),
    (-59.747, -1.6, "mirror"),
    (-39.272, -16.395, None),  # 5
    (24.903, -0.8, 1.51633),
    (20.602, -0.4, None),
    (-39.052, 0.4, "mirror"),
    (20.602, 0.8, 1.51633),
    (24.903, 15.595, None),  # 10
    (-10.218, 0.8, 1.51633),
    (-39.272, 1.6, 1.51633),
    (-59.747, 0.8, 1.8061),
    (-21.595, 13.29662, None),  # 14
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
