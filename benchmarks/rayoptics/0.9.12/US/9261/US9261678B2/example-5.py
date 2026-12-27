"""US9261678B2/example-5: camera lens, 14 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.26679, 0.4222, (1.7725, 49.6)),  # 1
    (10.230017, 0.0167, None),
    (2.427674, 0.0833, (1.618, 63.33)),
    (1.219412, 0.4488, None),
    (2.804126, 0.0833, (1.80809, 22.76)),  # 5
    (1.113167, 0.5405, None),
    (5.301905, 0.0833, (1.497, 81.54)),
    (1.448442, 0.7905, None),
    (21.620563, 0.5555, (1.8061, 40.92)),
    (-0.986576, 0.1444, (1.72825, 28.46)),  # 10
    (-9.626014, 0.3005, None),
    (-239.036909, 0.0944, (1.8061, 40.92)),
    (1.595095, 0.4, (1.84666, 23.78)),
    (-4.443908, 0.3055, None),
    (0.0, 0.2255, None),  # 15: stop
    (1.303008, 0.3055, (1.48749, 70.23)),
    (1.523723, 0.4449, None),
    (3.472078, 0.0833, (1.80518, 25.42)),
    (1.147274, 0.4055, (1.497, 81.54)),
    (-3.773128, 0.0167, None),  # 20
    (-7.35023, 0.3833, (1.497, 81.54)),
    (-1.09914, 0.0833, (1.80518, 25.42)),
    (-2.543342, 0.0167, None),
    (3.670545, 0.3833, (1.56883, 56.36)),
    (-3.818854, 1.3887, None),  # 25
    (0.0, 0.1278, (1.5168, 64.2)),
    (0.0, 0.3202, None),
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
