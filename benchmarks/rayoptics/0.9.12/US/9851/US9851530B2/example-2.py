"""US9851530B2/example-2: camera lens, 12 elements, 35.018 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.018 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.65122, 3.5, (1.883, 40.76)),  # 1
    (-232.07002, 0.1, None),
    (108.09062, 1.0, (1.84666, 23.78)),
    (18.69234, 1.776, None),
    (21.04681, 3.121, (1.92286, 18.9)),  # 5
    (45.25263, 6.424, None),
    (0.0, 2.019, None),  # 7: stop
    (-32.83587, 0.75, (1.69895, 30.13)),
    (60.03509, 4.31, None),
    (-12.97209, 1.0, (1.92286, 20.88)),  # 10
    (-415.73288, 5.958, (1.741, 52.64)),
    (-18.37525, 0.1, None),
    (-174.08885, 4.416, (2.00272, 19.32)),
    (-29.05233, 8.339, None),
    (32.73181, 6.449, (1.497, 81.61)),  # 15
    (-44.67042, 0.75, (1.883, 40.76)),
    (-135.70383, 21.346, None),
    (34.77601, 1.14, (1.92119, 23.96)),
    (18.03657, 6.005, (1.497, 81.54)),
    (335.43687, 2.0, None),  # 20
    (71.51078, 3.0, (1.51633, 64.14)),
    (281.10027, 2.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 15.375, None),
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
