"""US7158320B2/table-12: wide-angle lens, 10 elements, 20.48 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 20.48 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.269, 2.0, (1.58913, 61.2)),  # 1
    (20.119, 6.87, None),
    (48.531, 2.0, (1.559625, 61.2)),
    (19.727, 6.05, None),
    (89.373, 9.03, (1.58913, 61.2)),  # 5
    (-61.508, 1.5, None),
    (24.467, 1.05, (1.772499, 49.6)),
    (9.621, 3.86, None),
    (37.997, 4.55, (1.805177, 25.4)),
    (609.94, 0.1, None),  # 10
    (49.94, 9.34, (1.51633, 64.2)),
    (-13.87, 0.5, None),
    (0.0, 5.6, None),  # 13: stop
    (-27.617, 1.9, (1.6727, 32.1)),
    (31.694, 0.61, None),  # 15
    (2706.86, 1.0, (1.805177, 25.4)),
    (43.627, 3.58, (1.48749, 70.2)),
    (-19.991, 0.1, None),
    (-96.27, 3.06, (1.772499, 46.9)),
    (-23.12, 35.88, None),  # 20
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
