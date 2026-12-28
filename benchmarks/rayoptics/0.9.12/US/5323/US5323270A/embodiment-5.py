"""US5323270A/embodiment-5: camera lens, 9 elements, 588 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 588 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.5168, 64.1)),  # 1
    (0.0, 1.2, None),
    (201.438, 18.0, (1.49782, 82.6)),
    (-1821.902, 0.9, None),
    (201.189, 19.0, (1.49782, 82.6)),  # 5
    (-794.165, 6.6, None),
    (-627.182, 7.0, (1.75692, 31.7)),
    (551.955, 103.43, None),
    (101.17, 5.0, (1.713, 54)),
    (49.452, 13.0, (1.59319, 67.9)),  # 10
    (145.498, 7.2137, None),
    (-90000, 7.0, (1.80518, 25.4)),
    (-122.159, 3.3, (1.713, 54)),
    (110.402, 6.9, None),  # 14: stop
    (-1527.933, 3.3, (1.6935, 53.8)),  # 15
    (130.26, 17.8751, None),
    (218.27, 7.0, (1.49782, 82.6)),
    (-187.896, 65.2, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 135.31, None),  # 20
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
