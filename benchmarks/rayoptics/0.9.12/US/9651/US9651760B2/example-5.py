"""US9651760B2/example-5: telephoto lens, 13 elements, 100 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 100 / 1.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (383.0355, 3.611, (1.48749, 70.24)),  # 1
    (-310.9583, 0.0556, None),
    (76.4886, 6.7446, (1.48749, 70.24)),
    (499.1253, 0.393, None),
    (58.9244, 8.6694, (1.497, 81.54)),  # 5
    (-169.4609, 2.7778, (1.788, 47.37)),
    (98.3216, 1.334, None),
    (50.7202, 2.7833, (1.788, 47.37)),
    (32.5176, 8.3335, (1.497, 81.54)),
    (-1421.9893, 5.59, None),  # 10
    (-190.1831, 5.187, (1.92286, 18.9)),
    (-113.8834, 4.4052, (1.48749, 70.24)),
    (31.9482, 11.76, None),
    (0.0, 0.7945, None),  # 14: stop
    (34.6333, 2.2281, (1.883, 40.76)),  # 15
    (25.8206, 6.1211, (1.59522, 67.73)),
    (-92.5123, 2.1111, None),
    (81.4665, 8.1521, (1.84666, 23.88)),
    (122.508, 3.9411, (1.744, 44.79)),
    (16.6545, 8.3335, None),  # 20
    (19.91, 7.8228, (1.497, 81.54)),
    (38.0541, 12.6446, None),
    (0.0, 1.1111, (1.51633, 64.14)),
    (0.0, 3.3971, None),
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
