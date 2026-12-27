"""US11079569B2/embodiment-1: camera lens, 5 elements, 3.126 mm, f/1.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.126 / 1.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.071, 0.4, (1.64, 67.5)),  # 1
    (2.707, 5.198, None),
    (0.0, -0.027, None),  # 3: stop
    (29.131, 0.702, (1.77, 49.6)),
    (-15.118, 2.361, None),  # 5
    (-56.593, 0.841, (1.86, 37.6)),
    (-7.798, 0.1, None),
    (8.539, 2.373, (1.62, 63.4)),
    (-4.558, 0.401, (2.01, 17)),
    (-12.555, 4.913, None),  # 10
    (0.0, 0.4, (1.52, 54.5)),
    (0.0, 0.125, None),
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
