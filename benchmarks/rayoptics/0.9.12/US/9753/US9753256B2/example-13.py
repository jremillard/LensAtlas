"""US9753256B2/example-13: camera lens, 6 elements, 9.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.65 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.842, 1.49998, (1.5891, 61.1)),  # 1
    (6.5174, 1.5, None),
    (-48.2171, 2.50001, (1.618, 63.3)),
    (-12.4938, 0.1, None),
    (6.167, 2.99999, (1.8348, 42.7)),  # 5
    (11.9971, 0.89995, None),
    (0.0, 0.5, None),  # 7: stop
    (-11.535, 0.70004, (1.9229, 18.9)),
    (8.822, 0.58372, None),
    (0.0, 2.49999, (1.883, 40.8)),  # 10
    (-6.8968, 0.10003, None),
    (11.0561, 2.20004, (1.618, 63.3)),
    (0.0, 4.8, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.45232, None),  # 15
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
