"""US9612424B2/example-4: camera lens, 16 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.251613, 0.3417, (1.883, 40.76)),  # 1
    (-13.16385, 0.0984, (1.497, 81.54)),
    (0.833197, 0.4858, None),
    (2.287082, 0.0622, (1.883, 40.76)),
    (1.108452, 0.3389, None),  # 5
    (-0.958608, 0.053, (1.80809, 22.76)),
    (1.392784, 0.3359, (1.71299, 53.87)),
    (-1.982001, 0.0572, None),
    (-3.354714, 0.1648, (1.85026, 32.27)),
    (-1.534351, 0.0076, None),  # 10
    (2.058689, 0.2368, (1.84666, 23.88)),
    (-4.787336, 0.5037, None),
    (-1.954583, 0.0486, (1.804, 46.58)),
    (13.888474, 0.1726, (1.58913, 61.14)),
    (-1.480484, 0.2234, None),  # 15
    (0.0, 0.3101, None),  # 16: stop
    (3.579404, 0.0562, (1.883, 40.76)),
    (0.968996, 0.2218, (1.497, 81.54)),
    (-2.681773, 0.0815, None),
    (-0.867107, 0.0482, (1.59551, 39.24)),  # 20
    (-2.905403, 0.028, None),
    (-3.34795, 0.2924, (1.497, 81.54)),
    (-0.701811, 0.0514, (1.84666, 23.88)),
    (-1.158778, 0.008, None),
    (-7.066487, 0.2092, (1.788, 47.37)),  # 25
    (-1.54052, 0.008, None),
    (6.018227, 0.1662, (1.83481, 42.71)),
    (-6.018227, 0.2007, None),
    (0.0, 0.0923, (1.51633, 64.14)),
    (0.0, 1.1239, None),  # 30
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
