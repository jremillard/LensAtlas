"""US12831104B2/example-7: camera lens, 15 elements, 73.18 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 73.18 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.3436, 3.855, (1.9229, 18.9)),  # 1
    (240.9219, 0.1, None),
    (109.1989, 5.811, (1.7495, 35.28)),
    (-148.8703, 1.0, (1.9229, 20.88)),
    (100.0, 11.212, None),  # 5
    (40.0083, 1.0, (1.9037, 31.31)),
    (23.8536, 8.324, (1.6968, 55.53)),
    (541.8771, 3.546, None),
    (0.0, 2.242, None),  # 9: stop
    (-102.6387, 2.695, (1.859, 22.73)),  # 10
    (-47.9027, 1.94, (1.553, 55.07)),
    (32.6973, 21.558, None),
    (34.278, 7.412, (1.7015, 41.24)),
    (-122.6095, 0.204, None),
    (-30343.067, 1.113, (1.9537, 32.32)),  # 15
    (31.2978, 6.189, (1.7639, 48.49)),
    (-1254.1635, 1.4, None),
    (141.835, 5.0, (1.5378, 74.7)),
    (-48.4566, 1.0, (1.6398, 34.47)),
    (90.6288, 2.112, None),  # 20
    (240.5167, 1.001, (1.8548, 24.8)),
    (37.9682, 0.1, None),
    (37.4387, 12.07, (2.0007, 25.46)),
    (-277.6337, 5.753, None),
    (-23.7721, 1.076, (1.673, 38.26)),  # 25
    (-96.5381, 9.0, None),
    (0.0, 1.6, (1.5168, 63.88)),
    (0.0, 1.007556, None),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
