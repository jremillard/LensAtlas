"""US6008949A/example-1: eyepiece, 6 elements, 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-102.02, 3.92, (1.834, 37.2)),  # 1: stop
    (-32, 8.5, None),
    (-15.5, 1.8, (1.62004, 36.3)),
    (2199.12, 0.82, None),
    (-139.43, 7.86, (1.713, 53.8)),  # 5
    (-20.32, 0.2, None),
    (35.37, 4.57, (1.7725, 49.6)),
    (344.79, 0.2, None),
    (19.15, 1.5, (1.84666, 23.8)),
    (11.1, 5.4, (1.713, 53.8)),  # 10
    (19.92, 15.8207, None),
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
