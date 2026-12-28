"""US4978205A/embodiment-1: telephoto lens, 11 elements, 297 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 297 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.927, 15.6, (1.49782, 82.6)),  # 1
    (13476.664, 0.3, None),
    (114.12, 16.5, (1.49782, 82.6)),
    (-473.43, 3.7, None),
    (-370.5, 4.5, (1.7495, 35.2)),  # 5
    (307.534, 35.98, None),
    (83.463, 2.3, (1.713, 53.9)),
    (37.445, 12.9, (1.5186, 69.9)),
    (179.291, 3.01, None),
    (221.841, 7.6, (1.80384, 33.9)),  # 10
    (-81.907, 1.9, (1.60311, 60.7)),
    (89.196, 4.0, None),
    (0.0, 1.4, None),  # 13: stop
    (-140, 1.9, (1.7481, 52.3)),
    (70.483, 14.84, None),  # 15
    (135.437, 6.9, (1.49782, 82.6)),
    (-72.013, 1.6, None),
    (-51.654, 6.5, (1.79504, 28.6)),
    (-207.775, 5.5, None),
    (-336.248, 5.6, (1.75692, 31.6)),  # 20
    (-66.78, 38.35, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 78.5, None),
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
