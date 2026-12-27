"""US9612426B2/example-3: camera lens, 11 elements, 1 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 1.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.924482, 0.0816, (1.84666, 23.83)),  # 1
    (2.650829, 0.049, None),
    (0.849021, 0.066, (1.59522, 67.74)),
    (1.944972, 0.0013, None),
    (0.56795, 0.0831, (1.59522, 67.74)),  # 5
    (0.744087, 0.035, None),
    (3.320346, 0.0386, (1.76182, 26.52)),
    (0.299526, 0.0182, None),
    (0.321067, 0.1062, (1.7725, 49.6)),
    (-0.636875, 0.014, (1.673, 38.15)),  # 10
    (0.313129, 0.084, None),
    (0.0, 0.0855, None),  # 12: stop
    (-0.302898, 0.0141, (1.84666, 23.83)),
    (-1.014509, 0.0653, (1.92286, 20.88)),
    (-0.433587, 0.0703, None),  # 15
    (3.5771, 0.0845, (1.7725, 49.6)),
    (-0.615896, 0.0406, None),
    (1.628171, 0.0812, (1.59522, 67.74)),
    (-0.597712, 0.0193, (1.58144, 40.75)),
    (5.179977, 0.4532, None),  # 20
    (0.0, 0.0133, (1.5168, 64.2)),
    (0.0, 0.0027, None),
    (0.0, 0.0173, (1.5168, 64.2)),
    (0.0, 0.0784, None),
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
