"""US9470873B2/example-7: camera lens, 15 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.35715, 0.1652, (1.83481, 42.73)),  # 1
    (-69.59278, 0.0069, None),
    (1.5669, 0.076, (1.497, 81.54)),
    (0.68277, 0.3392, None),
    (-2.12015, 0.0518, (1.80518, 25.42)),  # 5
    (1.21477, 0.3348, None),
    (-2.733, 0.2152, (1.83481, 42.73)),
    (-1.47603, 0.1337, None),
    (1.40467, 0.1657, (1.90366, 31.32)),
    (112.23599, 0.2036, None),  # 10
    (-10.80209, 0.0518, (1.57501, 41.5)),
    (1.82603, 0.1427, None),
    (-1.30234, 0.0518, (1.84661, 23.78)),
    (-3.59743, 0.1039, (1.497, 81.54)),
    (-1.71585, 0.0084, None),  # 15
    (-9.92938, 0.1225, (1.84661, 23.78)),
    (-1.66531, 0.0794, None),
    (0.0, 0.2157, None),  # 18: stop
    (3.2289, 0.0833, (1.804, 46.57)),
    (-14.83331, 0.2418, None),  # 20
    (10.80062, 0.0414, (1.62588, 35.7)),
    (1.15746, 0.0513, None),
    (2.80595, 0.3177, (1.497, 81.54)),
    (-0.64819, 0.1015, (1.84661, 23.78)),
    (-1.39929, 0.0069, None),  # 25
    (-12.93548, 0.086, (1.57099, 50.8)),
    (-3.3102, 0.3824, None),
    (0.0, 0.1674, (1.58913, 61.14)),
    (-1.46883, 0.8926, None),
    (0.0, 0.0794, (1.51633, 64.14)),  # 30
    (0.0, 0.2612, None),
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
