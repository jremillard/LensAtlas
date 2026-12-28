"""US3838911A/embodiment-1: telephoto lens, 5 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.297, 4.4, (1.62041, 60.2)),  # 1
    (355.454, 4.43, None),
    (29.103, 5.19, (1.48749, 69.8)),
    (0.0, 1.77, (1.76182, 26.5)),
    (74.89, 12.25, None),  # 5
    (0.0, 2.66, None),  # 6: stop
    (79.258, 1.79, (1.66998, 39.3)),
    (17.67, 14.7, None),
    (33.946, 2.52, (1.80518, 25.4)),
    (62.394, 37.4094, None),  # 10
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
