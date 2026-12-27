"""US10139600B2/example-3: camera lens, 14 elements, 106.94 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 106.94 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (110.1353, 3.4495, (1.95375, 32.32)),  # 1
    (265.6927, 0.1, None),
    (99.4077, 5.5109, (1.55032, 75.5)),
    (-630.137, 0.3633, None),
    (0.0, 1.7116, (1.56732, 42.82)),  # 5
    (52.9064, 5.6714, (1.883, 39.22)),
    (211.7495, 1.3537, None),
    (0.0, 1.7018, (1.60342, 38.03)),
    (28.9785, 10.7364, (1.55032, 75.5)),
    (0.0, 5.9336, None),  # 10
    (0.0, 4.6727, None),  # 11: stop
    (-307.9404, 3.5884, (1.85896, 22.73)),
    (-57.5212, 1.2056, (1.788, 47.37)),
    (49.417, 17.7604, None),
    (-438.0952, 5.7397, (1.55032, 75.5)),  # 15
    (-34.7529, 1.5321, (1.61293, 37.01)),
    (-161.1969, 0.1, None),
    (48.7483, 10.4064, (1.59282, 68.62)),
    (-76.6654, 1.84, (1.76182, 26.52)),
    (76.6654, 9.4094, None),  # 20
    (115.143, 6.992, (2.001, 29.13)),
    (-92.0934, 19.3196, None),
    (-38.2519, 1.5635, (1.5168, 64.2)),
    (-140.3347, 23.8233, None),
    (0.0, 3.2, (1.5168, 64.2)),  # 25
    (0.0, 1.0178, None),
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
