"""US6844991B2/example-1: fisheye lens, 8 elements, 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 10 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (70, 1.5, (1.60311, 60.68)),  # 1
    (14.9, 13.6, None),
    (36.5, 1.0, (1.7725, 49.61)),
    (15.3, 16.9, None),
    (-956.3, 1.0, (1.755, 52.32)),  # 5
    (10.25, 3.6, (1.68893, 31.07)),
    (-66.6, 0.85, None),
    (0.0, 8.2, None),  # 8: stop
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 3.98, None),  # 10
    (78.5, 2.43, (1.456, 90.3)),
    (-32.6, 1.0, None),
    (-232.9, 1.0, (1.84666, 23.78)),
    (27.2, 4.0, (1.48749, 70.24)),
    (-29.9, 0.1, None),  # 15
    (41.2, 3.78, (1.48749, 70.24)),
    (-45.873, 38.0, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
