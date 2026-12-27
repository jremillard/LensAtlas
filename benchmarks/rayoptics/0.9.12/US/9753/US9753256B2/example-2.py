"""US9753256B2/example-2: camera lens, 6 elements, 9.32 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.7495, 1.3, (1.5891, 61.1)),  # 1
    (6.3224, 1.70175, None),
    (-259.9001, 2.30075, (1.618, 63.3)),
    (-12.5331, 0.1, None),
    (5.639, 2.5, (1.883, 40.8)),  # 5
    (10.9906, 0.76316, None),
    (0.0, 0.2951, None),  # 7: stop
    (-41.188, 0.80359, (1.9229, 18.9)),
    (5.8918, 0.80239, None),
    (-12.1077, 2.5, (1.883, 40.8)),  # 10
    (-6.6584, 0.10064, None),
    (8.0472, 2.30312, (1.618, 63.3)),
    (-60.0, 5.0, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.16109, None),  # 15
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
