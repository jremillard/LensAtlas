"""US4660940A/example-3: camera lens, 8 elements, 100 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2661.09, 8.142, (1.51633, 64.1)),  # 1
    (-581.075, 0.354, None),
    (138.923, 4.425, (1.67003, 47.3)),
    (44.532, 22.213, None),
    (-132.516, 3.54, (1.62004, 36.3)),  # 5
    (74.338, 12.761, None),
    (983.662, 9.452, (1.71736, 29.5)),
    (-143.762, 0.531, None),
    (71.417, 21.062, (1.65844, 50.9)),
    (-181.489, 37.54, None),  # 10
    (0.0, 0.0, None),  # 11: stop
    (143.829, 9.982, (1.6968, 55.5)),
    (-34.956, 5.381, (1.834, 37.2)),
    (89.384, 4.425, None),
    (0.0, 5.823, (1.6968, 55.5)),  # 15
    (-65.134, 136.3738, None),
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
