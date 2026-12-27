"""US10401593B2/example-8: camera lens, 9 elements, 16.133 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 16.133 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.63461, 3.2, (1.51823, 58.9)),  # 1
    (12.78892, 2.55, None),
    (0.0, 2.3, (1.51742, 52.43)),
    (12.86389, 5.555, None),
    (26.84115, 4.5, (1.83481, 42.72)),  # 5
    (-12.93232, 1.589, (1.6398, 34.47)),
    (-78.66091, 8.5, None),
    (0.0, 0.692, None),  # 8: stop
    (12.01785, 4.2, (1.8515, 40.78)),
    (72.12516, 0.34, None),  # 10
    (0.0, 1.591, (1.76182, 26.52)),
    (9.28562, 1.95, None),
    (448.97458, 5.311, (1.6516, 58.55)),
    (-8.05, 1.493, (2.00069, 25.46)),
    (-16.93773, 1.529, None),  # 15
    (51.31113, 2.9, (1.95375, 32.32)),
    (-51.31113, 5.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 6.857, None),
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
