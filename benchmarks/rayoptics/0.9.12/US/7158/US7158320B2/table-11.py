"""US7158320B2/table-11: telephoto lens, 7 elements, 294.98 mm, f/4.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 294.98 / 4.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (216.85, 11.0, (1.48749, 70.2)),  # 1
    (-158.341, 4.0, (1.721507, 29.2)),
    (-1489.317, 0.15, None),
    (65.26, 9.1, (1.48749, 70.2)),
    (164.434, 59.51, None),  # 5
    (32.371, 4.43, (1.58913, 61.2)),
    (29.906, 14.82, None),
    (0.0, 2.18, None),  # 8: stop
    (69.758, 3.6, (1.592701, 35.3)),
    (-251.155, 2.0, None),  # 10
    (-73.122, 1.7, (1.772499, 49.6)),
    (91.481, 30.5, None),
    (0.0, 2.5, None),
    (592.425, 2.0, (1.51633, 64.2)),
    (0.0, 82.0, None),  # 15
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
