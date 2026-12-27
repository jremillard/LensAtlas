"""US7312935B2/example-4: camera lens, 8 elements, 51.8 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.8 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.799, 4.98, (1.78, 50)),  # 1
    (1318.972, 0.15, None),
    (30.962, 3.67, (1.885, 41)),
    (51.048, 1.69, None),
    (121.19, 5.0, (1.646, 32.2)),  # 5
    (19.013, 8.55, None),
    (0.0, 8.77, None),  # 7: stop
    (-18.27, 2.31, (1.8573, 25.8)),
    (-1074.998, 1.0, (1.5912, 31.7)),
    (-92.496, 4.65, (1.78, 50)),  # 10
    (-28.842, 0.15, None),
    (-152.856, 4.75, (1.8285, 45.1)),
    (-31.109, 0.15, None),
    (92.675, 3.4, (1.78, 50)),
    (-412.0039, 37.498884, None),  # 15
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
