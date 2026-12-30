"""Copying lens, 5 elements, 88.47 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d10
    1: (2.0, 2.222, 165.539505),
    2: (4.551, 5.056, 118.745097),
}


def rows(d2, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-46.446, 1.254, 1.80518),  # 1
        (-86.176, d2, None),
        (17.2, 5.08, 1.83481),
        (14.726, 3.94, None),
        (41.158, 3.185, 1.6779),  # 5
        (-41.158, 3.94, None),
        (-14.726, 5.06, 1.83481),
        (-17.2, d8, None),
        (86.176, 1.254, 1.80518),
        (46.446, d10, None),  # 10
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
print(json.dumps(out))
