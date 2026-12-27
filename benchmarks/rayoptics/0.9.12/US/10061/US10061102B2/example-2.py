"""US10061102B2/example-2: camera lens, 10 elements, 34.973 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 34.973 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (354.85779, 4.527, (1.72916, 54.68)),  # 1
    (-121.60188, 22.431, None),
    (-37.65443, 0.75, (1.516, 52)),
    (21.19558, 5.359, None),
    (88.3511, 3.88, (1.7374, 29.3)),  # 5
    (-509.17472, 7.054, None),
    (0.0, 6.824, None),  # 7: stop
    (-16.10327, 0.75, (1.93878, 18.06)),
    (-52.31776, 0.1, None),
    (-65.61344, 6.132, (1.6516, 58.55)),  # 10
    (-19.60151, 0.1, None),
    (-114.81816, 4.946, (2.00001, 15.11)),
    (-35.85072, 9.176, None),
    (71.31716, 7.844, (1.497, 81.61)),
    (-39.64674, 0.75, (1.80518, 25.42)),  # 15
    (-112.87567, 11.732, None),
    (44.74682, 0.75, (1.84666, 23.78)),
    (27.99472, 12.031, (1.497, 81.54)),
    (-130.67553, 4.1, None),
    (0.0, 1.431, (1.94732, 33.27)),  # 20
    (0.0, 29.499, None),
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
