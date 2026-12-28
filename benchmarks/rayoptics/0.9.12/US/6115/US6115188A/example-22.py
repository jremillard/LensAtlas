"""US6115188A/example-22: telephoto lens, 15 elements, 585.2 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 585.2 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 6.0, (1.51633, 64.1)),  # 1
    (0.0, 1.5, None),
    (231.902, 17.1, (1.496999, 81.5)),
    (-822.901, 43.59, None),
    (150.427, 13.97, (1.496999, 81.5)),  # 5
    (2167.786, 2.59, None),
    (-949.347, 5.9, (1.834807, 42.7)),
    (242.065, 40.72, None),
    (114.154, 13.86, (1.43387, 95.1)),
    (4153.906, 0.5, None),  # 10
    (83.069, 5.0, (1.51633, 64.1)),
    (64.68, 45.86, None),
    (543.282, 4.65, (1.805181, 25.4)),
    (-253.137, 3.3, (1.834807, 42.7)),
    (130.218, 98.91, None),  # 15
    (0.0, 7.02, None),  # 16: stop
    (138, 2.0, (1.846658, 23.9)),
    (65.924, 4.66, (1.603112, 60.6)),
    (-335.894, 12.07, None),
    (102.528, 2.75, (1.846658, 23.9)),  # 20
    (-341.854, 1.65, (1.603112, 60.6)),
    (47.129, 3.77, None),
    (-149.43, 1.6, (1.804, 46.6)),
    (105.15, 3.52, None),
    (121.151, 2.8, (1.72, 43.7)),  # 25
    (-888.536, 6.96, None),
    (79.378, 4.27, (1.7495, 35)),
    (-194.536, 1.9, (1.846658, 23.9)),
    (218.38, 12.0, None),
    (0.0, 2.0, (1.51633, 64.4)),  # 30
    (0.0, 103.78, None),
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
