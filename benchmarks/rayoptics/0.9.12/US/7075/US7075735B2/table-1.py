"""US7075735B2/table-1: camera lens, 7 elements, 5 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 5 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.993, 2.0, (1.72916, 54.68)),  # 1
    (15.223, 4.0, None),
    (0.0, 2.26, (1.7725, 49.6)),
    (22.203, 1.1, None),
    (31.402, 3.0, (1.78472, 25.68)),  # 5
    (358.141, 17.0, None),
    (0.0, 49.76, None),
    (0.0, 8.24, None),  # 8: stop
    (18.41, 3.13, (1.7725, 49.6)),
    (-116.92, 0.1, None),  # 10
    (11.528, 2.7, (1.72916, 54.68)),
    (31.126, 1.0, None),
    (0.0, 1.5, (1.84666, 23.78)),
    (9.136, 3.14, None),
    (13.443, 2.38, (1.51633, 64.14)),  # 15
    (-193.123, 11.7, None),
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
