"""US5663834A/embodiment-1: eyepiece, 7 elements, 22.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-184.93, 1.7, (1.80518, 25.4)),  # 1: stop
    (31.22, 7.11, (1.58913, 61.2)),
    (-18.73, 28.84, None),
    (73.98, 5.05, (1.58913, 61.2)),
    (-38, 2.0, (1.80518, 25.4)),  # 5
    (-48, 0.5, None),
    (38.56, 4.94, (1.58913, 61.2)),
    (-263.19, 9.05, None),
    (-59.2, 1.5, (1.5168, 64.2)),
    (10.42, 6.01, (1.80518, 25.4)),  # 10
    (13.33, -5.3256, None),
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
