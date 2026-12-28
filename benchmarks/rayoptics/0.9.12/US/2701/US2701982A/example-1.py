"""US2701982A/example-1: camera lens, 8 elements, 100 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (164.13, 10.99, (1.6751, 32.3)),  # 1
    (559.2, 0.23, None),
    (100.12, 11.45, (1.6689, 46.7)),
    (213.54, 0.23, None),
    (58.04, 22.95, (1.6913, 53.8)),  # 5
    (2551.1, 2.58, (1.6751, 32.3)),
    (32.39, 15.68, None),
    (0.0, 14.98, None),  # 8: stop
    (-40.42, 2.74, (1.6992, 30.2)),
    (192.98, 27.92, (1.6204, 60.2)),  # 10
    (-55.53, 0.23, None),
    (192.98, 7.98, (1.6913, 53.8)),
    (-225.3, 0.23, None),
    (175.09, 8.48, (1.6913, 53.8)),
    (-203.55, 56.0, None),  # 15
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
