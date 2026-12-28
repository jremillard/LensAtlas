"""US7715116B2/embodiment-7: telephoto lens, 8 elements, 291 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 291 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (145.383, 8.0, (1.48749, 70.2)),  # 1
    (2212.492, 0.5, None),
    (84.98, 12.52, (1.43875, 95)),
    (-334.381, 2.23, None),
    (-375.882, 5.0, (1.8, 44.1)),  # 5
    (342.663, 54.85, None),
    (44.773, 2.3, (1.79952, 41.3)),
    (28.743, 9.32, (1.497, 81.6)),
    (577.155, 3.5, None),
    (0.0, 3.5, None),  # 10: stop
    (240.82, 6.3, (1.80518, 25.4)),
    (-70.504, 2.8, (1.7426, 44.4)),
    (32.934, 56.96, None),
    (-44.149, 3.5, (1.69883, 29.6)),
    (-38.307, 56.93, None),  # 15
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
