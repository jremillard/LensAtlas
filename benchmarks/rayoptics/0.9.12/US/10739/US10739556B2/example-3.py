"""US10739556B2/example-3: telephoto lens, 15 elements, 242.475 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 242.475 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (240.83579, 5.856, (1.48749, 70.24)),  # 1
    (-438.6026, 0.24, None),
    (72.43191, 10.738, (1.497, 81.54)),
    (-438.58802, 2.172, (1.66687, 58.16)),
    (104.01262, 0.289, None),  # 5
    (50.3697, 4.283, (1.51742, 52.43)),
    (34.88005, 9.594, (1.497, 81.54)),
    (78.78298, 6.939, None),
    (53.17916, 3.526, (2.00069, 25.46)),
    (77.81585, 2.05, (1.834, 37.34)),  # 10
    (35.11509, 16.665, None),
    (44.92113, 1.144, (1.58144, 40.75)),
    (28.72721, 7.67, (1.497, 81.54)),
    (356.04089, 10.167, None),
    (0.0, 5.412, None),  # 15: stop
    (-438.63193, 1.089, (1.91082, 35.25)),
    (41.77814, 2.615, None),
    (-88.58014, 1.793, (1.64, 60.08)),
    (30.42554, 4.002, (1.80518, 25.42)),
    (189.70353, 1.253, None),  # 20
    (83.37183, 0.961, (1.89286, 20.36)),
    (39.60945, 9.682, (1.67003, 47.23)),
    (-94.19744, 25.624, None),
    (136.55297, 3.58, (1.65818, 32.99)),
    (-1554.5869, 83.028, None),  # 25
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.004, None),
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
print(json.dumps(out))
