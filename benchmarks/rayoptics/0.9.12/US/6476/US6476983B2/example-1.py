"""US6476983B2/example-1: eyepiece, 7 elements, 11.965 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.965 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.315, 1.0, (1.48749, 70.2)),  # 1: stop
    (33.749, 2.15, None),
    (-27.454, 4.35, (1.834, 37.2)),
    (-11.85, 9.5, None),
    (-17.426, 1.3, (1.84666, 23.8)),  # 5
    (197.696, 8.0, (1.6968, 55.5)),
    (-17.58, 0.2, None),
    (0.0, 4.35, (1.6968, 55.5)),
    (-35.76, 0.2, None),
    (25.434, 1.4, (1.80518, 25.4)),  # 10
    (16.518, 7.55, (1.6968, 55.5)),
    (-171.524, 14.8241, None),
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
