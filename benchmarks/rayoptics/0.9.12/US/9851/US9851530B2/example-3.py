"""US9851530B2/example-3: camera lens, 12 elements, 35.483 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.483 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (109.00319, 3.003, (1.72916, 54.68)),  # 1
    (-188.02387, 0.1, None),
    (24.30372, 2.368, (1.80518, 25.42)),
    (16.0398, 4.032, None),
    (17.06331, 5.045, (1.89286, 20.36)),  # 5
    (18.97841, 5.792, None),
    (0.0, 1.714, None),  # 7: stop
    (-49.87089, 1.0, (1.84666, 23.78)),
    (42.83703, 3.74, None),
    (-13.31238, 2.246, (1.84666, 23.78)),  # 10
    (130.60979, 5.193, (1.755, 52.32)),
    (-20.14849, 0.1, None),
    (-577.0783, 3.897, (2.00272, 19.32)),
    (-32.43949, 12.789, None),
    (30.1026, 8.999, (1.497, 81.61)),  # 15
    (-43.63697, 1.32, (1.9165, 31.6)),
    (-120.9643, 13.368, None),
    (33.8796, 3.434, (1.9165, 31.6)),
    (16.41663, 6.6, (1.497, 81.54)),
    (180.00359, 2.0, None),  # 20
    (38.32929, 3.0, (1.51633, 64.14)),
    (143.99584, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 13.59, None),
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
