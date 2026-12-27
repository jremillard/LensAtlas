"""US9507127B2/example-11: camera lens, 7 elements, 4.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.5001, 0.8169, (1.755, 52.3)),  # 1
    (3.7724, 1.5, None),
    (15.2531, 2.1998, (1.883, 40.8)),
    (-39.228, 0.2497, None),
    (8.5962, 2.0854, (1.618, 63.3)),  # 5
    (-34.8086, 0.2, None),
    (0.0, 0.7498, None),  # 7: stop
    (-80.2577, 0.8876, (1.9229, 18.9)),
    (8.581, 0.5, None),
    (-101.4073, 2.5995, (1.9037, 31.3)),  # 10
    (-6.9601, 0.1072, None),
    (5.766, 3.0003, (1.618, 63.3)),
    (-11.2633, 1.2264, None),
    (-6.8653, 0.8503, (1.9591, 17.5)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.57427, None),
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
