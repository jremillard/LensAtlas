"""US7903349B2/example-3: camera lens, 5 elements, 6.54 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.54 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-8.979, 1.0, (1.62004, 36.3)),  # 1
    (7.038, 2.41, None),
    (28.58, 2.04, (1.883, 40.8)),
    (-12.35, 0.2, None),
    (6.886, 3.87, (1.83481, 42.7)),  # 5
    (49.94, 0.14, None),
    (0.0, 0.9, None),  # 7: stop
    (19.82, 0.97, (1.92286, 18.9)),
    (3.592, 0.48, None),
    (5.115, 2.68, (1.883, 40.8)),  # 10
    (-39.01, 4.63, None),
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
