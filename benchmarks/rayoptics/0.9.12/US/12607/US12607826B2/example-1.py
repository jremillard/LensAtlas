"""US12607826B2/example-1: wide-angle lens, 11 elements, 4.77 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 4.77 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (28.343, 1.75, (2.001, 29.1)),  # 1
    (9.613, 8.11, None),
    (18.666, 0.95, (1.95375, 32.3)),
    (10.629, 7.18, None),
    (-12.328, 0.95, (1.883, 40.8)),  # 5
    (41.971, 1.81, None),
    (-92.352, 3.5, (2.00069, 25.5)),
    (-15.446, 1.0, None),
    (0.0, 13.0, (1.883, 40.8)),
    (0.0, 3.0, None),  # 10
    (0.0, 0.5, None),  # 11: stop
    (23.042, 0.7, (1.90043, 37.4)),
    (12.054, 3.8, (1.54072, 47.2)),
    (-17.283, 0.25, None),
    (0.0, 12.0, (1.883, 40.8)),  # 15
    (0.0, 3.1, None),
    (10.0, 3.59, (1.43875, 94.7)),
    (-12.548, 0.2, None),
    (-13.486, 0.85, (1.83481, 42.7)),
    (10.509, 4.12, (1.497, 81.5)),  # 20
    (-18.811, 0.3, None),
    (26.6, 0.75, (1.90043, 37.4)),
    (10.3, 5.33, (1.497, 81.5)),
    (-24.585, 13.51, None),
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
