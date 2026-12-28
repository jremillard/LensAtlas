"""US4709998A/embodiment-1: telephoto lens, 9 elements, 100 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.011, 3.92, (1.48749, 70.15)),  # 1
    (728.935, 0.17, None),
    (44.498, 3.98, (1.456, 90.31)),
    (-192.731, 0.91, None),
    (-177.214, 1.65, (1.6727, 32.1)),  # 5
    (84.509, 0.17, None),
    (26.5, 2.67, (1.48749, 70.15)),
    (54.802, 10.17, None),
    (185.681, 1.99, (1.80518, 25.43)),
    (-105.924, 0.97, (1.6125, 44.9)),  # 10
    (16.356, 18.26, None),  # 11: stop
    (32.629, 1.59, (1.51728, 69.56)),
    (86.198, 2.16, None),
    (-162.379, 1.65, (1.66446, 35.71)),
    (-36.411, 0.91, None),  # 15
    (-33.495, 0.97, (1.6779, 50.72)),
    (-206.402, 33.5098, None),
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
