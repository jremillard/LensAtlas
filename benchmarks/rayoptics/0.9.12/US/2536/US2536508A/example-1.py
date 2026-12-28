"""US2536508A/example-1: camera lens, 5 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.14, 21.35, (1.6073, 49.2)),  # 1
    (-300.75, 10.66, None),
    (-83.76, 15.01, (1.7234, 38)),
    (-40.3, 7.9, (1.6483, 33.8)),
    (53.73, 14.15, None),  # 5
    (0.0, 6.0, None),  # 6: stop
    (167.28, 11.84, (1.6204, 60.3)),
    (-167.28, 0.79, None),
    (120.11, 22.13, (1.6204, 60.3)),
    (-122.48, 69.0, None),  # 10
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
