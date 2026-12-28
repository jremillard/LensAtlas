"""US6246833B1/example-1: camera lens, 12 elements, 98.811 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 98.811 / 2.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.31, 7.72, (1.60311, 60.6)),  # 1
    (-142.343, 0.15, None),
    (46.979, 8.6, (1.48749, 70.2)),
    (-70.36, 1.85, (1.834, 37.2)),
    (93.869, 0.15, None),  # 5
    (46.984, 5.02, (1.48749, 70.2)),
    (376.053, 1.62, None),
    (257.987, 1.4, (1.7495, 35.3)),
    (22.692, 4.8, None),
    (-61.296, 1.4, (1.51742, 52.4)),  # 10
    (26.68, 4.49, (1.84666, 23.8)),
    (425.16, 18.82, None),
    (0.0, 3.0, None),  # 13: stop
    (0.0, 18.09, None),
    (202.342, 4.14, (1.6968, 55.5)),  # 15
    (-50.157, 2.71, None),
    (77.498, 7.71, (1.7725, 49.6)),
    (-28.063, 1.6, (1.80518, 25.4)),
    (418.31, 5.55, None),
    (-74.49, 8.28, (1.84666, 23.8)),  # 20
    (-21.527, 1.6, (1.834, 37.2)),
    (323.565, 52.3112, None),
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
