"""US4720183A/table-1: eyepiece, 8 elements, 15.695 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.695 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-56.3118, 3.39373, (1.53996, 59.71)),  # 1: stop
    (46.2614, 4.1225, None),
    (-221.12, 5.86885, (1.84666, 23.83)),
    (-33.9786, 14.06033, None),
    (-23.38768, 3.57986, (1.62004, 36.37)),  # 5
    (83.8454, 11.6589, None),
    (-26.7386, 10.75047, (1.62041, 60.32)),
    (-23.4904, 0.41, None),
    (-4353.465, 12.4375, (1.62041, 60.32)),
    (-50.5861, 24.826, None),  # 10
    (57.4022, 14.0534, (1.62041, 60.32)),
    (-104.509, 0.41, None),
    (25.6419, 12.152, (1.63854, 55.42)),
    (-59.6482, 1.294, (1.80518, 25.43)),
    (46.1346, 16.2116, None),  # 15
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
