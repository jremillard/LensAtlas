"""US6717739B2/embodiment-1: stereo microscope objective, 8 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 56.18  # printed for the strongest magnification

ROWS = [  # radius (0 is flat), thickness, index
    (240.91, 28.09, 1.497),  # 1
    (-425.0, 14.33, None),
    (-103.47, 10.36, 1.61336),
    (162.05, 23.85, 1.80518),
    (-1128.57, 0.5, None),  # 5
    (572.97, 9.99, 1.61336),
    (119.86, 52.31, 1.497),
    (-137.39, 0.25, None),
    (145.47, 9.99, 1.80518),
    (76.18, 41.95, 1.497),  # 10
    (-2181.33, 1.25, None),
    (65.47, 48.69, 1.497),
    (291.92, 42.15251, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
