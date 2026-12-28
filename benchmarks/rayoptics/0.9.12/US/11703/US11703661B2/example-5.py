"""US11703661B2/example-5: telephoto lens, 17 elements, 100 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 100 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (135.888, 6.84, (1.72369, 53)),  # 1
    (-115.562, 0.15, None),
    (61.428, 3.38, (1.75473, 50.2)),
    (187.686, 2.63, None),
    (-135.294, 1.8, (1.76718, 26.7)),  # 5
    (49.929, 1.6, None),
    (50.07, 4.92, (1.497, 81.5)),
    (-192.389, 0.3, None),
    (82.266, 3.38, (1.53775, 74.7)),
    (-287.607, 1.5, None),  # 10
    (-113.832, 1.4, (1.70918, 54.4)),
    (34.188, 4.6, None),
    (-103.7, 1.35, (1.66449, 55.4)),
    (34.735, 4.0, (1.81005, 22.8)),
    (458.768, 29.4, None),  # 15
    (0.0, 2.14, None),
    (0.0, 0.5, None),  # 17: stop
    (96.696, 4.58, (1.73793, 51.7)),
    (-81.642, 0.5, None),
    (99.748, 6.46, (1.618, 63.3)),  # 20
    (-43.552, 1.9, (1.77125, 29)),
    (-93.348, 8.15, None),
    (-51.925, 1.45, (1.952, 33.1)),
    (76.545, 9.2, None),
    (138.178, 4.84, (1.66343, 33.5)),  # 25
    (-42.688, 26.23, None),
    (304.844, 5.4, (1.51702, 56.5)),
    (-30.611, 1.6, (2.001, 29.1)),
    (-159.422, 3.0, None),
    (-69.902, 1.5, (1.73865, 28.7)),  # 30
    (33.51, 5.89, (2.001, 29.1)),
    (264.92, 10.0, None),
    (0.0, 1.26, (1.51633, 64)),
    (0.0, 4.95, None),
]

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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[31:-1])
)
print(json.dumps(out))
