"""US9507127B2/example-10: camera lens, 7 elements, 5.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.07 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-20.8811, 0.7999, (1.5891, 61.1)),  # 1
    (5.0328, 1.4999, None),
    (76.2125, 2.1998, (1.9229, 18.9)),
    (-15.7371, 0.2496, None),
    (5.5323, 2.1999, (1.618, 63.3)),  # 5
    (-13.2582, 0.2, None),
    (0.0, 0.7001, None),  # 7: stop
    (-6.6598, 0.7999, (1.9229, 18.9)),
    (8.7959, 0.5, None),
    (0.0, 2.5995, (1.9037, 31.3)),  # 10
    (-5.992, 0.1072, None),
    (6.3803, 3.0002, (1.618, 63.3)),
    (-20.8543, 0.8502, None),
    (-11.9979, 0.8502, (1.7847, 26.3)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.96081, None),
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
