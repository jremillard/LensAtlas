"""US9638891B2/example-6: camera lens, 8 elements, 12.014 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 12.014 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.12632, 2.652, (1.51633, 64.14)),  # 1
    (-56.12632, 0.964, None),
    (10.31403, 2.449, (1.48749, 70.24)),
    (6.20898, 5.779, None),
    (-7.32792, 0.924, (1.52249, 59.83)),  # 5
    (15.27726, 0.84, None),
    (0.0, 4.081, (1.71299, 53.87)),
    (-12.55029, 1.5, None),
    (0.0, 1.675, None),  # 9: stop
    (89.28003, 3.769, (1.71299, 53.87)),  # 10
    (-10.11136, 2.728, (1.84666, 23.78)),
    (-14.52566, 0.1, None),
    (15.55263, 3.474, (1.80518, 25.42)),
    (7.97565, 4.92, (1.497, 81.54)),
    (-55.44826, 10.0, None),  # 15
    (0.0, 0.5, (1.51633, 64.14)),
    (0.0, 0.896, None),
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
