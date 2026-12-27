"""US8427763B2/table-7: camera lens, 9 elements, 32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.3452, 3.29, (1.497, 81.54)),  # 1
    (223.9692, 0.1, None),
    (28.3068, 3.84, (1.5924, 68.36)),
    (127.2352, 0.1, None),
    (20.6648, 5.85, (1.816, 46.62)),  # 5
    (23.4794, 1.55, None),
    (46.6282, 1.47, (1.6727, 32.1)),
    (11.4452, 4.07, None),
    (0.0, 5.02, None),  # 9: stop
    (-12.5129, 1.0, (1.6989, 30.13)),  # 10
    (77.833, 6.92, (1.883, 40.76)),
    (-21.0744, 0.1, None),
    (174.0421, 3.16, (1.755, 52.32)),
    (-39.3712, 0.1, None),
    (34.3162, 4.76, (1.883, 40.76)),  # 15
    (-36.3229, 1.3, (1.7618, 26.52)),
    (61.422, 8.64, None),
    (0.0, 1.0, (1.5168, 64.1)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.5168, 64.1)),  # 20
    (0.0, 0.4, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.5, None),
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
