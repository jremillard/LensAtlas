"""US8427762B2/example-4: camera lens, 10 elements, 133.3 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 133.3 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.402, 10.56, (1.59282, 68.6)),  # 1
    (-1157.708, 0.15, None),
    (69.524, 5.89, (1.84666, 23.9)),
    (181.327, 1.78, None),
    (558.435, 3.5, (1.8, 29.8)),  # 5
    (32.649, 13.67, (1.55332, 71.7)),
    (310.611, 0.15, None),
    (25.606, 3.5, (1.51633, 64.1)),
    (23.843, 11.87, None),
    (0.0, 3.26, None),  # 10: stop
    (-387.775, 7.83, (1.84666, 23.9)),
    (-37.589, 2.0, (1.79952, 42.2)),
    (45.068, 21.84, None),
    (-55.751, 2.0, (1.7552, 27.5)),
    (73.482, 9.26, (1.804, 46.6)),  # 15
    (-55.518, 1.57, None),
    (83.836, 8.21, (1.883, 40.8)),
    (-1879.098, 51.86, None),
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
