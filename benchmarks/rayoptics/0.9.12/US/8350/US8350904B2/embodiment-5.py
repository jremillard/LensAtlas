"""US8350904B2/embodiment-5: microscope objective, 14 elements, 17.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 17.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.6639, 6.2002, (1.673, 38.15)),  # 1: stop
    (89.4578, 2.8792, (1.51633, 64.14)),
    (49.4408, 0.4711, None),
    (23.1951, 6.7506, (1.43875, 94.93)),
    (-269.0801, 2.2529, (1.6779, 55.34)),  # 5
    (13.4674, 8.0005, None),
    (-17.6631, 1.4623, (1.6134, 44.27)),
    (75.1969, 6.0817, (1.43875, 94.93)),
    (-20.5004, 0.1, None),
    (23.158, 11.1972, (1.43875, 94.93)),  # 10
    (-16.3, 1.5162, (1.7725, 49.6)),
    (-93.3973, 0.1237, None),
    (42.3002, 6.8945, (1.43875, 94.93)),
    (-24.5253, 1.1724, (1.6134, 44.27)),
    (25.8669, 9.1035, (1.497, 81.54)),  # 15
    (-24.4853, 0.9221, None),
    (24.4816, 4.4545, (1.56907, 71.3)),
    (60.6772, 0.2919, None),
    (10.3743, 8.1166, (1.6779, 55.34)),
    (6.9771, 5.7708, (1.83481, 42.71)),  # 20
    (7.0516, 1.1279, None),
    (0.0, 0.17, (1.521, 56.02)),
    (0.0, 0.0001, None),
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
