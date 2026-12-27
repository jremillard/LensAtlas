"""US9122038B2/example-4: camera lens, 13 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.63366, 0.11181, (1.7725, 49.6)),  # 1
    (-20.71973, 0.01285, None),
    (1.18288, 0.05226, (1.51633, 64.14)),
    (0.69925, 0.34507, None),
    (-2.11102, 0.04569, (1.48749, 70.23)),  # 5
    (1.08753, 0.08186, None),
    (1.97066, 0.04, (1.51633, 64.14)),
    (1.16296, 0.09734, None),
    (2.34112, 0.38011, (1.755, 52.32)),
    (-2.31413, 0.11942, None),  # 10
    (0.0, 0.05711, None),
    (0.89782, 0.23604, (1.7725, 49.6)),
    (-1.172, 0.03608, (1.59551, 39.24)),
    (0.74388, 0.18409, None),
    (0.0, 0.382, None),  # 15: stop
    (-4.65863, 0.07211, (1.71299, 53.87)),
    (-1.21902, 0.0708, None),
    (-0.57366, 0.03897, (1.59551, 39.24)),
    (1.67253, 0.31349, (1.497, 81.54)),
    (-0.74806, 0.00571, None),  # 20
    (59.26118, 0.09571, (1.618, 63.33)),
    (-2.01957, 0.00571, None),
    (5.53018, 0.04504, (1.59551, 39.24)),
    (1.61864, 0.14037, (1.755, 52.32)),
    (-6.4185, 0.89209, None),  # 25
    (0.0, 0.10851, (1.5168, 64.2)),
    (0.0, 0.05713, None),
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
