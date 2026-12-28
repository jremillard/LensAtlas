"""US4699475A/embodiment-7: camera lens, 16 elements, 36.2 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 36.2 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.69, 1.3, (1.805, 25.3)),  # 1
    (58.13, 0.4, None),
    (66.23, 6.2, (1.603, 60.6)),
    (-128.09, 0.1, None),
    (33.14, 3.9, (1.603, 60.6)),  # 5
    (67.54, 1.0, None),
    (62.79, 1.0, (1.796, 45.5)),
    (17.07, 3.0, None),
    (-213.87, 3.5, (1.805, 25.3)),
    (-20.49, 1.0, (1.796, 45.5)),  # 10
    (-194.15, 2.7, None),
    (-21.48, 1.0, (1.713, 53.9)),
    (17.23, 3.5, (1.796, 40.9)),
    (-696.58, 11.72, None),
    (0.0, 0.8, None),  # 15: stop
    (122.05, 4.0, (1.713, 53.9)),
    (-24.8, 0.4, None),
    (-21.54, 1.0, (1.805, 25.3)),
    (-38.91, 0.1, None),
    (35.07, 2.0, (1.568, 56)),  # 20
    (72.08, 10.84, None),
    (21.96, 4.0, (1.563, 60.8)),
    (34.58, 1.5, (1.796, 45.5)),
    (20.5, 2.0, None),
    (104.25, 4.0, (1.518, 60.3)),  # 25
    (-31.38, 0.1, None),
    (-95.95, 5.5, (1.563, 60.8)),
    (-16.37, 1.4, (1.796, 40.9)),
    (-45.88, 52.36, None),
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
