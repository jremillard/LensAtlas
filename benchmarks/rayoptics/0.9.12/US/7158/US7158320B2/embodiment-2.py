"""US7158320B2/embodiment-2: wide-angle lens, 11 elements, 20.5 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 20.5 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.585, 2.0, (1.58913, 61.2)),  # 1
    (20.744, 6.87, None),
    (54.273, 2.0, (1.559625, 61.2)),
    (23.026, 6.05, None),
    (87.546, 9.03, (1.58913, 61.2)),  # 5
    (-62.508, 1.5, None),
    (22.69, 1.05, (1.772499, 49.6)),
    (10.276, 3.86, None),
    (46.75, 7.14, (1.805177, 25.4)),
    (-1963.864, 0.1, None),  # 10
    (59.12, 9.06, (1.51633, 64.2)),
    (-15.275, 0.5, None),
    (0.0, 5.6, None),  # 13: stop
    (-27.617, 1.9, (1.6727, 32.1)),
    (31.694, 0.8, None),  # 15
    (-204.218, 1.7, (1.805177, 25.4)),
    (-67.77, 0.1, (1.72934, 11.51)),
    (-296.207, 3.3, (1.48749, 70.2)),
    (-16.237, 0.1, None),
    (-127.852, 3.06, (1.772499, 49.6)),  # 20
    (-33.513, 35.380183, None),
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
