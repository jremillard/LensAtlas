"""US9164261B2/example-3: wide-angle lens, 14 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.306968, 0.4315, (1.788, 47.37)),  # 1
    (7.647596, 0.0084, None),
    (2.768525, 0.1014, (1.62041, 60.29)),
    (1.227372, 0.4262, None),
    (5.60781, 0.08, (1.84666, 23.78)),  # 5
    (1.188096, 0.4781, None),
    (-2.756411, 1.2274, (1.48749, 70.23)),
    (-2.18579, 0.0112, None),
    (1.775367, 0.073, (1.60738, 56.81)),
    (1.109011, 0.1545, None),  # 10
    (2.372777, 0.8005, (1.69895, 30.13)),
    (52.532386, 0.2285, None),
    (0.0, 0.2431, None),  # 13: stop
    (-2.648723, 0.0751, (1.804, 46.57)),
    (1.395202, 0.4398, (1.6668, 33.05)),  # 15
    (-3.343522, 0.0427, None),
    (2.839179, 0.416, (1.497, 81.54)),
    (-1.627656, 0.2135, None),
    (2.122874, 0.4002, (1.497, 81.54)),
    (-1.590514, 0.0374, (1.6727, 32.1)),  # 20
    (-8.934843, 0.1172, None),
    (2.345081, 0.056, (1.8044, 39.59)),
    (1.22924, 0.2091, None),
    (2.272133, 0.587, (1.58913, 61.14)),
    (-1.047162, 0.056, (1.72825, 28.46)),  # 25
    (-9.46224, 0.2668, None),
    (0.0, 0.1227, (1.51633, 64)),
    (0.0, 1.1605, None),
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
