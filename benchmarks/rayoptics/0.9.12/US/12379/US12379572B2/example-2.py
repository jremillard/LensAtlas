"""US12379572B2/example-2: telephoto lens, 15 elements, 290.926 mm, f/4.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 290.926 / 4.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (229.05819, 3.94, (1.48749, 70.24)),  # 1
    (0.0, 50.039, None),
    (157.28918, 5.815, (1.48749, 70.44)),
    (0.0, 27.5, None),
    (78.79379, 6.303, (1.43875, 94.66)),  # 5
    (-664.3874, 2.26, (1.61293, 36.96)),
    (120.85248, 10.931, None),
    (36.23141, 5.271, (1.43875, 94.94)),
    (57.94102, 1.51, (1.64769, 33.84)),
    (34.42606, 6.94, None),  # 10
    (-463.6725, 1.26, (1.7888, 28.43)),
    (91.34182, 2.786, (1.92286, 20.88)),
    (549.29784, 17.492, None),
    (79.13268, 3.337, (1.48749, 70.44)),
    (0.0, 21.96, None),  # 15
    (0.0, 2.0, None),  # 16: stop
    (207.43313, 3.119, (1.86966, 20.02)),
    (-61.49828, 1.01, (1.54814, 45.78)),
    (35.4571, 3.719, None),
    (-50.68199, 0.8, (1.834, 37.21)),  # 20
    (116.39442, 3.308, None),
    (85.3724, 1.0, (1.84666, 23.78)),
    (43.35052, 3.792, (1.56883, 56.36)),
    (-62.16924, 28.407, None),
    (150.43571, 2.413, (1.61293, 36.96)),  # 25
    (-178.50209, 59.772, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 2.378, None),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
print(json.dumps(out))
