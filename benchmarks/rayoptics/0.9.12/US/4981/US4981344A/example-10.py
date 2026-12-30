"""Symmetric wide-angle copying lens, 140 mm F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (477.167, 3.2, 1.59551),  # 1
    (117.959, 1.9, None),
    (33.095, 6.4, 1.7856),
    (45.366, 3.6, 1.64796),
    (27.473, 1.3, None),  # 5
    (50.058, 2.1, 1.7545),
    (119.78, 4.0, None),
    (0.0, 4.0, None),
    (-119.78, 2.1, 1.7545),
    (-50.058, 1.3, None),  # 10
    (-27.473, 3.6, 1.64769),
    (-45.366, 6.4, 1.7856),
    (-33.095, 1.9, None),
    (-117.959, 3.2, 1.59551),
    (-477.167, 261.606, None),  # 15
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
