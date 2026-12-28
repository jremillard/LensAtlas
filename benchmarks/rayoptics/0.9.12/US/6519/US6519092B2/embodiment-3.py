"""US6519092B2/embodiment-3: microscope objective, 16 elements, 2 mm, NA 1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.6

ROWS = [  # radius (0 is flat), thickness, index
    (8.031, 2.083, 1.80518),  # 1
    (25.968, 6.144, 1.8044),
    (2.929, 2.2, None),
    (-3.45, 7.864, 1.52682),
    (50.0, 4.808, 1.49782),  # 5
    (-7.829, 0.15, None),
    (-15.158, 1.0, 1.61266),
    (19.332, 6.3, 1.43385),
    (-10.443, 1.5, 1.788),
    (-13.523, 0.15, None),  # 10
    (35.703, 6.881, 1.43385),
    (-12.121, 1.1, 1.61266),
    (-31.346, 0.15, None),
    (13.67, 8.992, 1.43385),
    (-15.899, 1.0, 1.61266),  # 15
    (65.351, 0.15, None),
    (11.111, 5.256, 1.49782),
    (447.839, 1.0, 1.52682),
    (20.366, 0.1, None),
    (6.773, 3.446, 1.603),  # 20
    (13.302, 0.1, None),
    (3.212, 3.206, 2.02204),
    (1.113, 0.6, 1.80411),
    (0.0, 0.15, 1.80914),
    (0.0, 0.17, 1.80411),  # 25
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
