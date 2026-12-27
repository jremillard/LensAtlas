"""US8427763B2/table-25: camera lens, 9 elements, 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.9228, 4.24, (1.59319, 67.87)),  # 1
    (198.4893, 0.1, None),
    (25.2661, 3.45, (1.59319, 67.87)),
    (61.0768, 0.1, None),
    (21.7621, 5.6, (1.816, 46.62)),  # 5
    (22.6394, 1.41, None),
    (59.865, 1.3, (1.6727, 32.1)),
    (10.4447, 4.02, None),
    (0.0, 5.42, None),  # 9: stop
    (-10.7127, 1.3, (1.6727, 32.1)),  # 10
    (100.409, 3.97, (1.816, 46.62)),
    (-19.6771, 0.1, None),
    (-237.5005, 3.65, (1.755, 52.32)),
    (-23.2086, 1.2, None),
    (35.4041, 4.81, (1.883, 40.76)),  # 15
    (-38.2481, 1.5, (1.80518, 25.42)),
    (568.356, 7.9, None),
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),  # 20
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.498667, None),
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
