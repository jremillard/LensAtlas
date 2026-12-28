"""US20180364466A1/example-2: microscope objective, 11 elements, 3.628 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.628 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.0271, 1.0, (1.7725, 49.6)),  # 1: stop
    (5.4477, 3.222, (1.8081, 22.76)),
    (0.0, 1.823, None),
    (-7.054, 5.149, (1.48749, 70.23)),
    (6.3486, 6.27, (1.497, 81.54)),  # 5
    (-11.5352, 0.3, None),
    (38.588, 1.3, (1.65412, 39.68)),
    (9.2601, 4.432, (1.43875, 94.93)),
    (-21.1726, 0.3, None),
    (16.0599, 5.038, (1.43875, 94.93)),  # 10
    (-9.1992, 1.4, (1.762, 40.1)),
    (0.0, 0.4, None),
    (15.2733, 1.5, (1.56883, 56.36)),
    (8.5948, 6.122, (1.43875, 94.93)),
    (-14.3452, 0.4, None),  # 15
    (8.338, 3.941, (1.816, 46.62)),
    (25.6575, 5.5928, None),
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
