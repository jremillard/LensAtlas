"""US7184221B2/example-6: camera lens, 24 elements, 28.8 mm, f/3.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 28.8 / 3.59

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (119.245, 3.0, (1.834, 37.2)),  # 1
    (69.427, 8.31, (1.496999, 81.6)),
    (2874.028, 0.15, None),
    (81.906, 6.94, (1.496999, 81.6)),
    (1860.891, 1.8, None),  # 5
    (197.63, 1.9, (1.772499, 49.6)),
    (22.885, 6.75, None),
    (-142.776, 1.6, (1.834807, 42.7)),
    (48.995, 0.15, None),
    (36.01, 4.52, (1.698947, 30.1)),  # 10
    (-364.028, 2.34, None),
    (-38.722, 1.4, (1.834807, 42.7)),
    (63.605, 3.4, (1.84666, 23.9)),
    (-115.913, 43.28, None),
    (0.0, 1.4, None),  # 15: stop
    (151.712, 1.5, (1.805181, 25.4)),
    (49.354, 4.73, (1.48749, 70.2)),
    (-58.993, 0.15, None),
    (86.284, 2.99, (1.48749, 70.2)),
    (-132.595, 0.15, None),  # 20
    (46.167, 3.35, (1.572501, 57.7)),
    (-923.062, 1.9, None),
    (-145.199, 1.5, (1.651597, 58.5)),
    (143.348, 1.71, None),
    (-68.339, 1.5, (1.622992, 58.2)),  # 25
    (30.247, 3.6, (1.805181, 25.4)),
    (147.328, 15.72, None),
    (281.611, 1.5, (1.84666, 23.9)),
    (35.008, 6.33, (1.48749, 70.2)),
    (-42.191, 0.15, None),  # 30
    (122.418, 3.25, (1.517417, 52.4)),
    (-104.441, 0.15, None),
    (38.319, 6.6, (1.496999, 81.5)),
    (-45.455, 1.5, (1.806098, 41)),
    (-109.278, 1.1, None),  # 35
    (116.121, 1.5, (1.834807, 42.7)),
    (20.308, 0.54, None),
    (21.236, 9.37, (1.620041, 36.3)),
    (-29.161, 0.15, None),
    (-31.343, 1.8, (1.712995, 53.9)),  # 40
    (31.521, 6.06, None),
    (201.994, 4.0, (1.48749, 70.2)),
    (-248.556, 38.970635, None),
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
