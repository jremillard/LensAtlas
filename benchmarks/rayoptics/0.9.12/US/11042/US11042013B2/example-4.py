"""US11042013B2/example-4: telephoto lens, 8 elements, 31 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 303.0
STOP = 7
EPD = 31 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-340.0, 6.0, (1.804, 46.58)),  # 1
    (-62.37, 0.7, None),
    (20.82, 4.66, (1.804, 46.58)),
    (75.99, 3.54, None),
    (-77.02, 1.2, (1.59551, 39.24)),  # 5
    (10.8, 4.39, None),
    (0.0, 2.92, None),  # 7: stop
    (-29.88, 4.5, (1.56732, 42.82)),
    (83.42, 1.21, None),
    (1541.69, 8.0, (1.691, 54.82)),  # 10
    (-21.44, 2.2, None),
    (29.66, 5.25, (1.603, 65.44)),
    (-22.26, 0.92, None),
    (-21.38, 1.5, (1.62004, 36.26)),
    (21.05, 4.31, None),  # 15
    (35.82, 5.81, (1.713, 53.87)),
    (-33.32, 1.37, None),
    (0.0, 20.0, (1.58913, 61.14)),
    (0.0, 6.0, None),
    (0.0, 1.1, (1.51823, 58.9)),  # 20
    (0.0, 3.95, None),
    (0.0, 0.049034, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
