"""US5587837A/table-2: eyepiece, 6 elements, 37.084 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 37.084 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-21.56765, 7.62, (1.791896, 25.98)),  # 1: stop
    (-27.15108, 0.5595163, None),
    (236.5474, 12.7, (1.723398, 50.62)),
    (-44.69333, 0.5595163, None),
    (-670.814, 12.7, (1.694011, 54.92)),  # 5
    (-47.60189, 3.429, (1.791896, 25.98)),
    (58.77458, 2.238065, None),
    (86.04072, 10.16, (1.723398, 50.62)),
    (-112.6421, 1.398791, None),
    (62.72225, 7.62, (1.723398, 50.62)),  # 10
    (0.0, 28.321, None),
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
