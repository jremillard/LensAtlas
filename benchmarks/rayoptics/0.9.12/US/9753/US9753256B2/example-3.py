"""US9753256B2/example-3: camera lens, 6 elements, 9.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4317, 1.82, (1.5891, 61.1)),  # 1
    (5.9483, 1.70296, None),
    (-259.9002, 2.30076, (1.618, 63.3)),
    (-12.6016, 0.1, None),
    (5.7847, 2.5, (1.883, 40.8)),  # 5
    (10.9945, 0.85285, None),
    (0.0, 0.29614, None),  # 7: stop
    (-77.7245, 0.84974, (1.9229, 18.9)),
    (5.8504, 0.80282, None),
    (-11.8594, 2.5, (1.883, 40.8)),  # 10
    (-6.755, 0.10068, None),
    (8.2135, 2.30316, (1.618, 63.3)),
    (-60.0, 4.8, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.12396, None),  # 15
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
