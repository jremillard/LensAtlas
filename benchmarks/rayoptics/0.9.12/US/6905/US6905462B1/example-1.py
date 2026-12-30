"""Camera lens, 4 elements, 7.316 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.37  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (24.0, 1.6, 1.7692),  # 1
    (5.0, 9.85, None),
    (7.0, 3.2, 1.43875),
    (-11.0, 0.33, None),
    (7.0, 3.006, 1.51633),  # 5
    (-14.0, 1.988, 1.883),
    (16.0, 1.2, None),
    (0.0, 0.913, 1.744),
    (0.0, 1.615, 1.51633),
    (0.0, 1.254, 1.744),  # 10
    (0.0, 0.926, 1.744),
    (0.0, 0.5, None),
    (0.0, 0.7, 1.51633),
    (0.0, 4.805594, None),  # 14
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
