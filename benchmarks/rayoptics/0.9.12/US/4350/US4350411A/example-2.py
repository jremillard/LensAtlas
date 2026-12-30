"""Transfer lens of a cockpit display, 7 elements, f/0.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1181.789, 4.673, 1.78472),  # 1
    (140.179, 29.17, None),
    (863.839, 30.167, 1.713),
    (-174.308, 156.665, None),
    (454.175, 6.275, 1.78472),  # 5
    (129.746, 62.697, 1.58913),
    (-254.457, 0.919, None),
    (178.588, 46.682, 1.58913),
    (-751.714, 186.082, None),
    (-99.114, 8.48, 1.58913),  # 10
    (-150.049, 33.213, None),
    (-99.114, 9.452, 1.58913),
    (-150.049, 161.059, None),  # 13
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
