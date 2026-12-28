"""US5724193A/embodiment-1: wide-angle lens, 9 elements, 16.79 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.79 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (114.3, 1.5, (1.7725, 49.6)),  # 1
    (13.8, 9.86, None),
    (-60.9, 1.5, (1.804, 46.6)),
    (29.592, 0.1, None),
    (23.707, 9.98, (1.7495, 35.3)),  # 5
    (-17.287, 4.22, (1.8061, 40.9)),
    (-87.167, 16.68, None),
    (0.0, 0.7, None),  # 8: stop
    (54.3, 2.45, (1.64769, 33.8)),
    (-54.3, 0.1, None),  # 10
    (22.91, 4.48, (1.48749, 70.2)),
    (-18.81, 6.54, (1.834, 37.2)),
    (-43.621, 0.96, None),
    (666.343, 1.5, (1.80518, 25.4)),
    (22.339, 1.4, None),  # 15
    (520.629, 2.77, (1.6516, 58.5)),
    (-27.09, 40.1291, None),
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
