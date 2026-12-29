"""US5627685A/example-1: camera lens, 11 elements, 295.4 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # the stop is 3.1279 behind it, no result depends on that
EPD = 295.4 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (314.096, 5.6467, (1.51633, 64.15)),  # 1
    (1048.7373, 0.15, None),
    (118.867, 14.0951, (1.43875, 94.97)),
    (-6593.8754, 0.15, None),
    (77.5748, 12.9173, (1.497, 81.61)),  # 5
    (235.7509, 1.9026, None),
    (241.6482, 4.45, (1.834, 37.16)),
    (73.2837, 42.2, None),
    (97.8095, 10.7405, (1.834, 37.16)),
    (-2064.267, 4.2924, None),  # 10
    (-215.9559, 6.9192, (1.80518, 25.43)),
    (-88.4628, 5.5, (1.6727, 32.1)),
    (125.6399, 5.1473, None),
    (254.9981, 3.3036, (1.6134, 43.84)),
    (41.7484, 8.7235, (1.80518, 25.43)),  # 15
    (58.2961, 40.8978, None),
    (535.6268, 2.24, (1.58144, 40.75)),
    (79.1612, 6.0962, (1.48749, 70.2)),
    (-115.5703, 113.1481, None),  # 19: stop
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
