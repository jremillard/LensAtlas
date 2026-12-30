"""Laser scanning lens, 7 elements, 749.35 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-111.215, 21.59, 1.63854),  # 1
    (-690.464, 8.25, None),
    (-290.18, 38.0, 1.48749),
    (-180.385, 1.0, None),
    (1321.4, 34.22, 1.6968),  # 5
    (-217.968, 37.82, None),
    (1103.738, 26.95, 1.48749),
    (-608.753, 55.8, None),
    (-218.895, 13.0, 1.74),
    (-617.952, 636.49, None),  # 10
    (1182.039, 65.96, 1.51633),
    (0.0, 56.18, None),
    (1182.039, 65.96, 1.51633),
    (0.0, 130.3689, None),  # 14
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
