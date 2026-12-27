"""US8767319B2/example-3: camera lens, 9 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 85 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (54.741, 11.5, (1.8042, 46.5)),  # 1
    (273.211, 0.15, None),
    (43.392, 9.0, (1.83481, 42.7)),
    (48.023, 5.082, None),
    (149.419, 2.0, (1.7552, 27.5)),  # 5
    (28.782, 15.17, None),
    (59.027, 4.0, (1.8042, 46.5)),
    (238.251, 1.993, None),
    (0.0, 5.691, None),  # 9: stop
    (-42.444, 1.5, (1.7552, 27.5)),  # 10
    (72.53, 3.793, None),
    (-149.425, 2.08, (1.90366, 31.3)),
    (-65.596, 0.15, None),
    (67.405, 6.8, (1.8042, 46.5)),
    (-60.737, 2.0, None),  # 15
    (-89.123, 1.2, (1.62004, 36.3)),
    (51.566, 3.622, None),
    (105.138, 10.7, (1.834, 37.4)),
    (-73.135, 39.35282, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
