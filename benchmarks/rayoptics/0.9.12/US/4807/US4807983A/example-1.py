"""US4807983A/example-1: camera lens, 8 elements, 51 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (246.54, 2.2, (1.72, 50.2)),  # 1
    (-81.01, 0.15, None),
    (22.17, 2.85, (1.7859, 44.2)),
    (58.52, 0.99, None),
    (-602.47, 1.46, (1.60342, 38)),  # 5
    (18.25, 6.05, None),
    (0.0, 3.0, None),  # 7: stop
    (-15.31, 2.52, (1.68893, 31.1)),
    (-139.71, 3.5, (1.713, 53.8)),
    (-19.65, 0.15, None),  # 10
    (330.52, 2.98, (1.7725, 49.6)),
    (-39.86, 0.88, None),
    (47.67, 1.6, (1.51633, 64.1)),
    (32.3, 4.15, None),
    (325.73, 1.8, (1.48749, 70.2)),  # 15
    (-768.13, 38.4629, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
