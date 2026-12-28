"""US8203795B2/table-1: camera lens, 12 elements, 58.7 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 58.7 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.54, 1.1, (1.84666, 23.8)),  # 1
    (27.448, 7.0, (1.618, 63.4)),
    (-80.567, 0.1, None),
    (30.472, 3.88, (1.883, 40.8)),
    (84.25, 1.8922, None),  # 5
    (0.0, 1.0, (1.6727, 32.2)),
    (23.281, 3.191, None),
    (-98.577, 1.0, (1.713, 53.9)),
    (18.42, 3.5, (1.84666, 23.8)),
    (45.542, 13.4085, None),  # 10
    (40.097, 3.03, (1.84666, 23.8)),
    (-506.86, 2.5, None),
    (0.0, 16.3183, None),  # 13: stop
    (-35.5, 1.0, (1.84666, 23.8)),
    (42.123, 5.49, (1.497, 81.6)),  # 15
    (-30.96, 0.1, None),
    (109.136, 3.73, (1.883, 40.8)),
    (-57.241, 0.1, None),
    (47.933, 3.33, (1.883, 40.8)),
    (352.589, 2.2302, None),  # 20
    (-102.127, 1.1, (1.62004, 36.3)),
    (40.255, 34.9999, None),
    (0.0, 3.7, (1.5168, 64.2)),
    (0.0, 0.554, None),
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
