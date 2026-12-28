"""US6115188A/example-1: telephoto lens, 15 elements, 293.58 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 293.58 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (130.154, 16.56, (1.496999, 81.5)),  # 1
    (-352.589, 14.11, None),
    (96.004, 11.02, (1.496999, 81.5)),
    (793.095, 4.07, None),
    (-311.697, 4.0, (1.785896, 44.2)),  # 5
    (127.604, 0.15, None),
    (79.467, 13.88, (1.43387, 95.1)),
    (-483.755, 0.17, None),
    (51.083, 5.9, (1.48749, 70.2)),
    (40.134, 26.71, None),  # 10
    (1686.885, 4.61, (1.805181, 25.4)),
    (-107.66, 2.2, (1.834807, 42.7)),
    (94.265, 40.4, None),
    (0.0, 8.51, None),  # 14: stop
    (79.49, 1.8, (1.846658, 23.9)),  # 15
    (35.239, 7.2, (1.719995, 50.2)),
    (-238.114, 0.95, None),
    (129.72, 4.25, (1.846658, 23.9)),
    (-97.425, 1.65, (1.603112, 60.6)),
    (36.658, 5.52, None),  # 20
    (-76.051, 1.6, (1.772499, 49.6)),
    (66.247, 2.82, None),
    (78.646, 9.3, (1.719995, 50.2)),
    (-39.586, 1.8, (1.834, 37.2)),
    (-155.699, 4.0, None),  # 25
    (81.751, 5.5, (1.696797, 55.5)),
    (0.0, 8.0, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 59.3221, None),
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
