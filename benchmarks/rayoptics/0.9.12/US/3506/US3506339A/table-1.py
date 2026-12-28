"""US3506339A/table-1: camera lens, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (500, 19.05, (1.67003, 47.2)),  # 1
    (6899.728, 0.53, None),
    (82, 4.2, (1.62041, 60.3)),
    (42.739, 33.7, None),
    (-180, 57.0, (1.6516, 58.5)),  # 5
    (-197.913, 0.5, None),
    (80, 14.0, (1.72, 42)),
    (-725.315, 9.746, None),
    (0.0, 4.754, None),  # 9: stop
    (-74, 2.0, (1.69895, 30)),  # 10
    (112.6, 6.0, None),
    (-270, 7.0, (1.62041, 60.3)),
    (-54.31, 0.3, None),
    (-1000, 6.0, (1.62041, 60.3)),
    (-107.077, 135.5554, None),  # 15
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
