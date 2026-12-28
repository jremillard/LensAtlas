"""US7586693B2/embodiment-1: telephoto lens, 14 elements, 392 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 392 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (285.3877, 16.0, (1.497, 81.6)),  # 1
    (-421.6575, 0.5051, None),
    (185.7245, 20.0, (1.49782, 82.5)),
    (-388.9697, 1.9992, None),
    (-352.9749, 6.5, (1.804, 46.6)),  # 5
    (364.9762, 131.1822, None),
    (80.7518, 4.5, (1.804, 46.6)),
    (53.4171, 19.0, (1.497, 81.6)),
    (-520.8937, 25.2481, None),
    (-333.5433, 2.7, (1.804, 46.6)),  # 10
    (66.1588, 6.6634, None),
    (-128.4998, 6.0, (1.84665, 23.8)),
    (-45.9588, 3.0, (1.48749, 70.2)),
    (95.7466, 23.0326, None),
    (0.0, 8.0, None),  # 15: stop
    (126.1382, 5.3, (1.62041, 60.3)),
    (-120.3545, 3.0101, None),
    (-72.0893, 1.1, (1.80518, 25.4)),
    (-302.003, 4.2508, None),
    (104.2272, 4.7, (1.69679, 55.5)),  # 20
    (-174.5058, 5.025, None),
    (133.6799, 1.0, (1.804, 46.6)),
    (35.875, 9.5, (1.6398, 34.5)),
    (-106.0068, 1.2307, None),
    (-130.9244, 1.5, (1.78472, 25.7)),  # 25
    (127.2319, 4.457, None),
    (0.0, 2.0, (1.51633, 64.1)),
    (0.0, 74.7298, None),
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
