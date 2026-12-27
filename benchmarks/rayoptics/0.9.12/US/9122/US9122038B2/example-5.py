"""US9122038B2/example-5: camera lens, 13 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.8291, 0.15374, (1.7725, 49.6)),  # 1
    (-4.12152, 0.01287, None),
    (1.12176, 0.05233, (1.51633, 64.14)),
    (0.68812, 0.34196, None),
    (-1.16157, 0.04576, (1.48749, 70.23)),  # 5
    (0.94298, 0.20508, None),
    (2.84005, 0.36665, (1.755, 52.32)),
    (-1.3388, 0.04375, (1.64769, 33.79)),
    (-2.06414, 0.01145, None),
    (0.0, 0.05719, None),  # 10
    (0.9309, 0.26146, (1.7725, 49.6)),
    (-1.28012, 0.03615, (1.59551, 39.24)),
    (0.75149, 0.1842, None),
    (0.0, 0.38546, None),  # 14: stop
    (-13.8554, 0.07213, (1.71299, 53.87)),  # 15
    (-1.46093, 0.06815, None),
    (-0.63339, 0.15717, (1.59551, 39.24)),
    (1.64561, 0.22973, (1.497, 81.54)),
    (-0.8663, 0.00572, None),
    (-27.56004, 0.09885, (1.618, 63.33)),  # 20
    (-1.76036, 0.00572, None),
    (5.49136, 0.04498, (1.59551, 39.24)),
    (1.63089, 0.13978, (1.755, 52.32)),
    (-6.46275, 0.8866, None),
    (0.0, 0.10867, (1.5168, 64.2)),  # 25
    (0.0, 0.05719, None),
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
