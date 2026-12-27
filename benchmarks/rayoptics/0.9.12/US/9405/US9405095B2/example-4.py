"""US9405095B2/example-4: camera lens, 9 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (81.50514, 8.543, (1.8061, 33.27)),  # 1
    (612.45693, 7.471, None),
    (53.44536, 10.255, (1.834, 37.16)),
    (71.74002, 1.51, None),
    (114.64171, 8.593, (1.53715, 74.81)),  # 5
    (-487.45056, 3.333, (1.84666, 23.78)),
    (30.52797, 18.693, None),
    (0.0, 10.168, None),  # 8: stop
    (-27.39761, 1.613, (1.51742, 52.43)),
    (158.78094, 12.547, (1.618, 63.33)),  # 10
    (-39.10354, 0.133, None),
    (548.33896, 5.111, (1.71299, 53.87)),
    (-74.49228, 15.19, None),
    (124.10376, 11.75, (1.497, 81.54)),
    (-106.99366, 4.0, (1.54814, 45.79)),  # 15
    (-2419.83302, 40.818, None),
    (0.0, 1.333, (1.5168, 64.2)),
    (0.0, 0.267, None),
    (0.0, 1.733, (1.5168, 64.2)),
    (0.0, 7.789, None),  # 20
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
