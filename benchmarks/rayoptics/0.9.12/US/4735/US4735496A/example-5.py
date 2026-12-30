"""Copying lens, 5 elements, 82.939 to 88.534 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (2.0, 2.222, 164.8458),
    2: (4.909, 5.453, 117.5036),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-46.804, 1.8, 1.64769),  # 1
        (-99.643, d2, None),
        (17.387, 5.742, 1.726),
        (14.815, 4.163, None),
        (39.466, 2.655, 1.618),  # 5
        (-39.466, 4.163, None),
        (-14.815, 5.742, 1.726),
        (-17.387, d8, None),
        (99.643, 1.8, 1.64769),
        (46.804, d10, None),  # 10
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
radius, thickness, index = table[4]
out["f3"] = focal_length(build([(radius, thickness, index), (table[5][0], 0.0, None)]))
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
