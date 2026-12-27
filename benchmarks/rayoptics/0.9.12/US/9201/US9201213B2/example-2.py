"""US9201213B2/example-2: telephoto lens, 11 elements, 1 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7443773, 0.02199, (1.60342, 38.03)),  # 1
    (0.7174787, 0.12665, None),
    (0.688239, 0.077, (1.801, 34.97)),
    (3.5629482, 0.05498, None),
    (0.407025, 0.16518, (1.497, 81.54)),  # 5
    (-4.358997, 0.0224, None),
    (-3.1771794, 0.02199, (1.54814, 45.79)),
    (0.2862833, 0.15395, None),
    (-0.429282, 0.02199, (1.51633, 64.14)),
    (0.3385717, 0.12646, (1.497, 81.54)),  # 10
    (-0.4963717, 0.03299, None),
    (0.0, 0.18347, None),  # 12: stop
    (0.5232582, 0.05498, (1.497, 81.54)),
    (10.901902, 0.03503, None),
    (0.5879067, 0.06598, (1.58913, 61.14)),  # 15
    (-0.659725, 0.01649, (1.68893, 31.07)),
    (0.438805, 0.16903, None),
    (0.7018087, 0.11291, (1.8, 29.84)),
    (-0.678683, 0.06115, None),
    (-0.4944473, 0.03299, (1.58144, 40.75)),  # 20
    (1.2213061, 0.05498, None),
    (0.0, 0.02529, (1.51632, 64)),
    (0.0, 0.26283, None),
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
print(json.dumps(out))
