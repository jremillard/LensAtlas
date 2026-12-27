"""US9541743B2/example-7: camera lens, 14 elements, 10 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 10 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (48.1363, 3.632, (1.62299, 58.16)),  # 1
    (-1316.2876, 0.614, None),
    (33.0425, 1.025, (1.63854, 55.38)),
    (15.6313, 3.864, None),
    (378.8269, 0.885, (1.72342, 37.95)),  # 5
    (22.6357, 3.917, None),
    (-25.7503, 0.774, (1.618, 63.33)),
    (25.7503, 6.511, None),
    (53.8423, 0.924, (1.74077, 27.79)),
    (15.7094, 8.168, (1.738, 32.26)),  # 10
    (-36.5776, 31.331, None),
    (43.9205, 2.554, (1.51823, 58.9)),
    (-72.8993, 9.979, None),
    (0.0, 4.836, None),  # 14: stop
    (-29.9496, 0.58, (1.7725, 49.6)),  # 15
    (-73.3444, 8.827, None),
    (228.24, 0.58, (1.8061, 33.27)),
    (16.9946, 0.088, None),
    (18.1462, 5.615, (1.497, 81.61)),
    (-9.2265, 0.064, None),  # 20
    (-9.093, 0.658, (1.83481, 42.73)),
    (51.994, 3.806, (1.62004, 36.26)),
    (-21.5508, 0.783, None),
    (0.0, 4.178, (1.497, 81.61)),
    (-15.0657, 0.231, None),  # 25
    (38.3182, 1.978, (1.70154, 41.24)),
    (0.0, 8.756, None),
    (0.0, 33.853, (1.51633, 64.14)),
    (0.0, 1.451, (1.50847, 61.19)),
    (0.0, 0.003394, None),  # 30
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
