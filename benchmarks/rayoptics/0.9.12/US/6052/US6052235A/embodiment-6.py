"""US6052235A/embodiment-6: camera lens, 13 elements, 82.43 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 82.43 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (120.17, 6.32, (1.48749, 70.2)),  # 1
    (-624.975, 0.15, None),
    (98.5, 2.5, (1.80518, 25.4)),
    (65, 0.41, None),
    (68.597, 7.22, (1.48749, 70.2)),  # 5
    (413.302, 4.9, None),
    (-1590, 1.6, (1.757, 47.8)),
    (19.92, 5.18, (1.84666, 23.9)),
    (55.762, 3.15, None),
    (-48.094, 1.4, (1.83481, 42.7)),  # 10
    (238.573, 24.29, None),
    (0.0, 0.6, None),  # 12: stop
    (161.88, 3.41, (1.72, 43.7)),
    (-81.843, 0.1, None),
    (41.189, 4.27, (1.48749, 70.2)),  # 15
    (-460.253, 6.99, None),
    (48.28, 4.9, (1.48749, 70.2)),
    (-48.28, 1.4, (1.80518, 25.4)),
    (77, 27.0, None),
    (76.7, 3.66, (1.51633, 64.1)),  # 20
    (-76.7, 17.72, None),
    (-26.946, 1.5, (1.7725, 49.6)),
    (50.845, 4.87, (1.78472, 25.7)),
    (-74.42, 38.972, None),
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
