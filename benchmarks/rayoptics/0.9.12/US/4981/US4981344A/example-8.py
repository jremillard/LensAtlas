"""Symmetric wide-angle copying lens, 140 mm F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-703.838, 2.5, 1.59551),  # 1
    (262.18, 0.2, None),
    (30.813, 7.0, 1.765),
    (57.694, 2.0, None),
    (39.169, 2.0, 1.683),  # 5
    (23.27, 3.0, None),
    (61.902, 3.1, 1.72),
    (109.469, 5.0, None),
    (0.0, 5.0, None),
    (-109.469, 3.1, 1.72),  # 10
    (-61.902, 3.0, None),
    (-23.27, 2.0, 1.683),
    (-39.169, 2.0, None),
    (-57.694, 7.0, 1.765),
    (-30.813, 0.2, None),  # 15
    (-262.18, 2.5, 1.59551),
    (703.838, 256.523, None),  # 17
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
