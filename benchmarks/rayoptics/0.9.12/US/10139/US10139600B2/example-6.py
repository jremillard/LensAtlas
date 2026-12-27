"""US10139600B2/example-6: camera lens, 14 elements, 108.53 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 108.53 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (87.9707, 4.6072, (1.91082, 35.25)),  # 1
    (265.6927, 0.1, None),
    (86.9451, 5.9801, (1.497, 81.61)),
    (-874.2744, 0.5169, None),
    (0.0, 1.8503, (1.51742, 52.43)),  # 5
    (65.0251, 4.5996, (1.883, 39.22)),
    (158.2965, 1.7996, None),
    (0.0, 1.7714, (1.6398, 34.49)),
    (31.9636, 10.3262, (1.55032, 75.5)),
    (0.0, 5.4736, None),  # 10
    (0.0, 4.3959, None),  # 11: stop
    (2965.9301, 3.5984, (1.86631, 21.68)),
    (-65.0753, 1.5185, (1.883, 39.22)),
    (52.652, 19.5212, None),
    (-270.6026, 3.8493, (1.55032, 75.5)),  # 15
    (-56.5189, 1.6333, (1.68893, 31.16)),
    (-114.5219, 0.1, None),
    (47.3377, 10.4058, (1.59282, 68.62)),
    (-83.0299, 1.8404, (1.76182, 26.61)),
    (83.0299, 9.5033, None),  # 20
    (111.7491, 6.8612, (2.001, 29.13)),
    (-104.9887, 18.8425, None),
    (-37.9292, 1.5636, (1.5168, 64.2)),
    (-576.1539, 20.7531, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.0274, None),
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
