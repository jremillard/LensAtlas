"""US9323036B2/example-2: microscope objective, 16 elements, 1.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.8 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.9978, 3.126, (1.738, 32.26)),  # 1: stop
    (-12.2963, 1.01, (1.6134, 44.27)),
    (0.0, 2.2255, None),
    (-154.6515, 0.8, (1.6134, 44.27)),
    (3.4454, 2.4057, None),  # 5
    (-2.5014, 1.35, (1.63775, 42.41)),
    (6.4368, 4.1228, (1.497, 81.54)),
    (-4.783, 0.2, None),
    (-10.3207, 0.95, (1.6134, 44.27)),
    (8.8933, 4.023, (1.497, 81.54)),  # 10
    (-12.1854, 0.2, None),
    (15.9911, 5.8915, (1.43875, 94.93)),
    (-7.0218, 1.3, (1.63775, 42.41)),
    (-24.0333, 0.55, None),
    (10.6638, 4.2321, (1.43875, 94.93)),  # 15
    (-84.3318, 1.3, (1.673, 38.15)),
    (7.7274, 6.585, (1.43875, 94.93)),
    (-15.1688, 0.5, None),
    (7.7957, 2.395, (1.497, 81.54)),
    (11.736, 0.2, None),  # 20
    (5.6822, 2.9694, (1.883, 40.76)),
    (9.2878, 0.2, None),
    (2.2113, 2.0, (1.883, 40.76)),
    (3, 0.6, (1.788, 47.37)),
    (0.0, 0.125, (1.78036, 19.07)),  # 25
    (0.0, 0.15, (1.788, 47.37)),
    (0.0, -0.0001, None),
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
