"""US9612424B2/example-3: camera lens, 15 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.85584, 0.3174, (1.6968, 55.53)),  # 1
    (57.348013, 0.008, None),
    (3.670022, 0.088, (1.618, 63.33)),
    (0.933027, 0.3779, None),
    (1.629257, 0.064, (1.618, 63.33)),  # 5
    (0.960176, 0.2858, None),
    (-1.223011, 0.068, (1.72047, 34.71)),
    (1.887217, 0.1658, None),
    (14.813114, 0.2105, (1.883, 40.76)),
    (-1.704882, 0.0078, None),  # 10
    (3.755185, 0.3398, (1.84661, 23.78)),
    (38.186375, 0.5177, None),
    (4.194478, 0.206, (1.497, 81.54)),
    (-2.014008, 0.011, None),
    (17.196508, 0.06, (1.51823, 58.9)),  # 15
    (2.203429, 0.1079, None),
    (0.0, 0.2608, None),  # 17: stop
    (3.488653, 0.1253, (1.84661, 23.78)),
    (17.896435, 0.1443, None),
    (1.152695, 0.056, (1.84661, 23.78)),  # 20
    (0.730268, 0.3205, (1.603, 65.44)),
    (-2.260322, 0.0139, None),
    (-5.05084, 0.048, (1.59551, 39.24)),
    (0.91088, 0.1459, None),
    (-8.364598, 0.3002, (1.497, 81.54)),  # 25
    (-0.654389, 0.0719, (1.883, 40.76)),
    (-2.041989, 0.008, None),
    (4.232574, 0.2617, (1.883, 40.76)),
    (-1.809584, 0.1999, None),
    (0.0, 0.0919, (1.51633, 64.14)),  # 30
    (0.0, 1.1196, None),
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
