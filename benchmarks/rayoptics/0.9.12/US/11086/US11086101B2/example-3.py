"""US11086101B2/example-3: wide-angle lens, 11 elements, 6.231 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 6.231 / 1.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.87585, 2.35, (1.7725, 49.6)),  # 1
    (10.26643, 3.34, None),
    (23.98787, 1.3, (1.7725, 49.6)),
    (10.6506, 3.01, None),
    (0.0, 1.1, (1.7725, 49.6)),  # 5
    (17.41308, 3.97, None),
    (20.84659, 4.53, (1.734, 51.47)),
    (-20.84659, 2.05, None),
    (23.15832, 1.31, (1.70154, 41.24)),
    (7.83393, 1.31, None),  # 10
    (33.88908, 4.32, (1.84666, 23.78)),
    (0.0, 5.81, None),
    (0.0, 4.77, None),  # 13: stop
    (64.21094, 3.53, (1.7725, 49.6)),
    (-15.56906, 0.2, None),  # 15
    (28.2834, 0.87, (1.58144, 40.89)),
    (11.27458, 0.42, None),
    (14.91348, 5.72, (1.48749, 70.44)),
    (-9.644, 0.88, (1.84666, 23.78)),
    (-43.60529, 0.55, None),  # 20
    (90.4584, 3.1, (1.7725, 49.6)),
    (-26.98842, 5.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 6.804, None),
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
