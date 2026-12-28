"""US7286303B2/table-1: camera lens, 9 elements, 45.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 45.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.9956, 1.5, (1.6968, 55.5)),  # 1
    (17.3927, 2.0, None),
    (35.0333, 3.0, (1.7552, 27.5)),
    (70.9037, 1.0, None),
    (20.4157, 3.5, (1.72, 50.3)),  # 5
    (-304.9499, 1.0, None),
    (200, 1.5, (1.62004, 36.3)),
    (16.6496, 4.0, None),
    (0.0, 4.0, None),  # 9: stop
    (-14.6537, 2.0, (1.71736, 29.5)),  # 10
    (233.334, 5.0, (1.7725, 49.6)),
    (-20.0075, 0.2, None),
    (257.9798, 3.5, (1.72, 50.3)),
    (-34.8265, 0.669, None),
    (61.6658, 1.0, (1.72, 50.3)),  # 15
    (36.9213, 1.8, None),
    (147.6397, 3.0, (1.54072, 47.2)),
    (-182.6472, 42.6054, None),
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
