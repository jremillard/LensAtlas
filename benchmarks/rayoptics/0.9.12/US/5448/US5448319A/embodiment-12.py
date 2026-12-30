"""Camera lens, 3 elements, 7 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (16.4817, 1.0, 1.48749),  # 1
    (5.9725, 9.6315, None),
    (0.0, 7.0, 1.51633),
    (0.0, 1.0, None),
    (0.0, 0.1, None),  # 5
    (3.5922, 1.8015, 1.84666),
    (2.5625, 0.486, None),
    (3.7333, 2.0, 1.48749),
    (-12.1472, 4.8432, None),
    (0.0, 4.53, 1.54771),  # 10
    (0.0, 0.8, 1.5242),
    (0.0, 0.999886, None),  # 12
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
