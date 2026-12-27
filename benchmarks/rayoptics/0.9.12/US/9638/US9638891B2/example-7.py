"""US9638891B2/example-7: camera lens, 8 elements, 12.011 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 12.011 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.86069, 3.992, (1.51633, 64.14)),  # 1
    (-63.52624, 0.17, None),
    (11.17338, 2.019, (1.48749, 70.24)),
    (5.94715, 4.871, None),
    (-7.47127, 2.475, (1.52249, 59.83)),  # 5
    (15.29695, 0.839, None),
    (0.0, 3.534, (1.71299, 53.87)),
    (-13.04438, 1.503, None),
    (0.0, 2.252, None),  # 9: stop
    (85.81249, 3.709, (1.62041, 60.29)),  # 10
    (-9.45564, 3.0, (1.82992, 23.68)),
    (-13.2544, 0.1, None),
    (15.793, 3.08, (1.71686, 29.42)),
    (7.87119, 3.714, (1.497, 81.54)),
    (-62.13155, 11.87, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.893, None),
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
