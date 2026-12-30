"""Telephoto lens, 7 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.606, 3.63, 1.80499),  # 1
    (44.872, 0.06, None),
    (28.543, 4.84, 1.80499),
    (32.756, 1.53, None),
    (84.203, 1.62, 1.6918),  # 5
    (23.258, 1.98, None),
    (45.6, 4.05, 1.805),
    (143.79, 10.39, None),
    (-80.291, 2.59, 1.80502),
    (-79.457, 0.7, None),  # 10
    (-46.565, 1.7, 1.59954),
    (207.691, 0.0, None),
    (207.691, 5.58, 1.80508),
    (-47.623, 74.957838, None),  # 14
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
