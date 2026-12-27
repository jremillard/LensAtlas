"""US10139600B2/example-2: camera lens, 14 elements, 107.27 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 107.27 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (106.3848, 3.5384, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (101.7009, 5.4244, (1.55032, 75.5)),
    (-630.137, 0.3749, None),
    (0.0, 1.7116, (1.56732, 42.82)),  # 5
    (52.802, 5.6122, (1.883, 39.22)),
    (199.7038, 1.4361, None),
    (0.0, 1.7023, (1.60342, 38.03)),
    (28.8426, 10.8019, (1.55032, 75.5)),
    (0.0, 5.934, None),  # 10
    (0.0, 4.5904, None),  # 11: stop
    (-327.2908, 3.5884, (1.84666, 23.88)),
    (-56.2879, 1.2056, (1.788, 47.37)),
    (49.3882, 17.8292, None),
    (-438.1328, 5.2541, (1.55032, 75.5)),  # 15
    (-37.9595, 1.5318, (1.61293, 37.01)),
    (-154.6615, 0.1, None),
    (48.3799, 10.1945, (1.59282, 68.62)),
    (-77.7556, 1.8396, (1.7847, 26.29)),
    (77.7556, 9.6988, None),  # 20
    (114.3439, 6.4986, (2.001, 29.13)),
    (-92.072, 19.3196, None),
    (-38.6067, 1.5176, (1.5168, 64.2)),
    (-155.0998, 23.7721, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.0212, None),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
