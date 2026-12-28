"""US6115188A/example-24: telephoto lens, 15 elements, 490.56 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 490.56 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.0, (1.51633, 64.1)),  # 1
    (0.0, 1.5, None),
    (239.798, 14.3, (1.496999, 81.5)),
    (-585.8, 48.85, None),
    (117.916, 14.4, (1.496999, 81.5)),  # 5
    (-4012.478, 1.78, None),
    (-597.656, 5.0, (1.834807, 42.7)),
    (193.601, 19.16, None),
    (98.885, 13.8, (1.43387, 95.1)),
    (-2042.619, 1.5, None),  # 10
    (69.144, 8.0, (1.51633, 64.1)),
    (52.129, 20.52, None),
    (734.785, 4.0, (1.805181, 25.4)),
    (-217.95, 3.0, (1.834807, 42.7)),
    (138.354, 93.55, None),  # 15
    (0.0, 17.65, None),  # 16: stop
    (164.033, 1.7, (1.846658, 23.9)),
    (44.438, 5.4, (1.834807, 42.7)),
    (-496.476, 1.5, None),
    (95.332, 3.3, (1.846658, 23.9)),  # 20
    (-205.46, 1.6, (1.6779, 55.3)),
    (38.854, 4.45, None),
    (-96.365, 1.7, (1.733997, 51.5)),
    (96.367, 3.23, None),
    (143.981, 4.0, (1.696797, 55.5)),  # 25
    (-389.655, 0.3, None),
    (62.574, 7.6, (1.517417, 52.4)),
    (-62.574, 1.8, (1.72, 43.7)),
    (-235.693, 30.0, None),
    (0.0, 2.2, (1.51633, 64.1)),  # 30
    (0.0, 70.28, None),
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
