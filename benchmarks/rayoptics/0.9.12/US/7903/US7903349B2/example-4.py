"""US7903349B2/example-4: camera lens, 5 elements, 6.08 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.08 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.31, 0.93, (1.58144, 40.7)),  # 1
    (6.168, 2.11, None),
    (33.55, 2.18, (1.883, 40.8)),
    (-8.84, 0.2, None),
    (4.94, 2.35, (1.883, 40.8)),  # 5
    (10.71, 0.17, None),
    (0.0, 0.96, None),  # 7: stop
    (20.01, 1.0, (2.14352, 17.8)),
    (3.281, 0.6, None),
    (6.086, 2.97, (1.883, 40.8)),  # 10
    (-8.518, 3.73, None),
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
