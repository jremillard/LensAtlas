"""US8416502B2/example-1: camera lens, 16 elements, 55.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 55.5 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (226.929, 1.7, (1.805, 25.4)),  # 1: stop
    (123.949, 12.04, (1.5957, 60.5)),
    (-353.548, 0.5, None),
    (59.378, 10.67, (1.497, 81.5)),
    (145.0, 0.5, None),  # 5
    (48.905, 8.27, (1.77354, 49.4)),
    (31.481, 13.03, None),
    (179.776, 1.7, (1.49814, 64.1)),
    (55.579, 6.5, None),
    (-135.0, 1.7, (1.49346, 66.3)),  # 10
    (41.531, 5.53, (1.82958, 34.8)),
    (978.174, 2.24, None),
    (-74.906, 1.7, (1.57171, 42.3)),
    (210.908, 60.72, None),
    (-41.246, 1.7, (1.72416, 37.1)),  # 15
    (86.206, 1.85, None),
    (-539.073, 3.65, (1.70795, 54.5)),
    (-67.957, 0.53, None),
    (98.301, 9.0, (1.805, 25.4)),
    (-88.981, 15.27, None),  # 20
    (69.107, 12.0, (1.497, 81.5)),
    (-65.744, 0.5, None),
    (150.798, 8.81, (1.497, 81.5)),
    (-43.038, 4.62, (1.72016, 32.3)),
    (48.078, 3.57, None),  # 25
    (246.574, 4.64, (1.487, 70.2)),
    (-136.913, 1.32, None),
    (63.234, 5.75, (1.70232, 55)),
    (903.292, 2.5, None),
    (0.0, 43.0, (1.51633, 64.1)),  # 30
    (0.0, 5.0, None),
    (0.0, 23.0, (1.80518, 25.4)),
    (0.0, 7.24, None),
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
