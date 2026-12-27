"""US9507127B2/example-9: camera lens, 7 elements, 5.06 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.06 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-18.8092, 0.8001, (1.5891, 61.1)),  # 1
    (4.5276, 1.4999, None),
    (20.9792, 2.1998, (1.9037, 31.3)),
    (-14.4218, 0.2496, None),
    (8.8946, 2.4999, (1.618, 63.3)),  # 5
    (-14.9806, 0.2, None),
    (0.0, 0.7, None),  # 7: stop
    (-12.0425, 0.7999, (1.9229, 18.9)),
    (9.1585, 0.5, None),
    (-60.0, 2.3999, (1.9037, 31.3)),  # 10
    (-6.6846, 0.1072, None),
    (6.1427, 3.0003, (1.618, 63.3)),
    (-8.9981, 0.8502, None),
    (-6.9016, 0.8502, (1.7847, 26.3)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.89703, None),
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
