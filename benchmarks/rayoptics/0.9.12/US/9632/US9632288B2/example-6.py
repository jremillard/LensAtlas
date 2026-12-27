"""US9632288B2/example-6: camera lens, 6 elements, 4.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.98 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.6671, 1.80002, (1.755, 52.3)),  # 1
    (2.7956, 1.35002, None),
    (12.0154, 2.20002, (1.618, 63.3)),
    (-52.055, 0.25, None),
    (0.0, 1.32455, None),  # 5: stop
    (30.9952, 1.20002, (1.9229, 18.9)),
    (8.9401, 0.46002, None),
    (0.0, 2.59995, (1.883, 40.8)),
    (-5.8769, 0.10724, None),
    (7.9636, 3.04999, (1.618, 63.3)),  # 10
    (-7.9636, 0.79999, None),
    (-8.5429, 0.85006, (1.9591, 17.5)),
    (-82.9671, 0.4, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 4.05296, None),  # 15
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
