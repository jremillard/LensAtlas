"""US9541743B2/example-15: camera lens, 15 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-308.9615, 0.685, (1.80518, 25.42)),  # 1
    (17.4931, 3.669, (1.72047, 34.71)),
    (-55.4171, 0.062, None),
    (22.1462, 1.813, (1.7725, 49.6)),
    (196.1507, 1.24, None),  # 5
    (54.9244, 0.558, (1.618, 63.33)),
    (9.494, 2.361, None),
    (-18.7868, 0.499, (1.48749, 70.23)),
    (10.5135, 1.382, (1.738, 32.26)),
    (29.6141, 10.588, None),  # 10
    (0.0, 1.861, None),  # 11: stop
    (-10.2665, 0.465, (1.7859, 44.2)),
    (16.9441, 0.012, None),
    (17.3787, 2.343, (1.51742, 52.43)),
    (-17.3787, 3.715, None),  # 15
    (46.7497, 1.159, (1.80518, 25.42)),
    (-46.7497, 8.042, None),
    (16.1146, 2.693, (1.497, 81.54)),
    (-135.8991, 4.532, None),
    (-96.4823, 0.561, (1.7859, 44.2)),  # 20
    (11.8321, 3.138, (1.497, 81.54)),
    (-16.0758, 0.091, None),
    (41.93, 1.381, (1.58913, 61.14)),
    (-41.93, 0.582, None),
    (-17.618, 0.527, (1.7552, 27.51)),  # 25
    (-66.5989, 1.973, None),
    (21.6119, 1.45, (1.62299, 58.16)),
    (0.0, 5.595, None),
    (0.0, 21.707, (1.51633, 64.14)),
    (0.0, 0.93, (1.50847, 61.19)),  # 30
    (0.0, 0.000202, None),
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
