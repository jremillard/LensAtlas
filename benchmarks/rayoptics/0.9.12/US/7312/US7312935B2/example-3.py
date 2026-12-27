"""US7312935B2/example-3: camera lens, 8 elements, 51.8 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.8 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.153, 4.59, (1.7808, 49.9)),  # 1
    (-664.747, 1.5, None),
    (32.303, 3.98, (1.885, 41)),
    (55.984, 2.11, None),
    (303.165, 5.0, (1.654, 31.5)),  # 5
    (21.855, 7.08, None),
    (0.0, 0.3, None),  # 7: stop
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 0.23, (1.5912, 31.7)),
    (-471.686, 6.09, None),  # 10
    (-20.113, 1.97, (1.8594, 26.2)),
    (-506.924, 5.83, (1.78, 50)),
    (-31.008, 0.15, None),
    (-147.555, 4.14, (1.885, 41)),
    (-34.876, 0.15, None),  # 15
    (99.367, 2.93, (1.78, 50)),
    (-397.5776, 37.505801, None),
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
