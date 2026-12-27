"""US8427765B2/embodiment-2: camera lens, 5 elements, 31.01 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 31.01 / 2.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.08, 3.25, (1.6968, 55.5)),  # 1
    (35.0, 0.33, None),
    (12.0, 1.98, (1.76182, 26.6)),
    (8.68, 5.0, None),
    (0.0, 5.07, None),  # 5: stop
    (-8.53, 0.9, (1.84666, 23.8)),
    (-39.37, 0.21, None),
    (-29.5, 3.24, (1.883, 40.8)),
    (-11.69, 0.33, None),
    (147.5, 3.46, (1.883, 40.8)),  # 10
    (-28.86, 21.58, None),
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
