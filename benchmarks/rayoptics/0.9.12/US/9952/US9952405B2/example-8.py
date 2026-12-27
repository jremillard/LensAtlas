"""US9952405B2/example-8: camera lens, 9 elements, 66.52 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 66.52 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.5849, 3.55, (1.883, 40.76)),  # 1
    (77.5887, 0.21, None),
    (25.6004, 5.44, (1.48749, 70.24)),
    (634.8097, 0.0383, None),
    (400.858, 1.88, (1.60342, 38.03)),  # 5
    (17.1994, 8.79, None),
    (0.0, 9.21, None),  # 7: stop
    (-21.3086, 2.51, (1.72825, 28.46)),
    (-181.9249, 0.42, None),
    (-312.712, 5.44, (1.7859, 44.2)),  # 10
    (-32.0629, 0.12, None),
    (-396.9838, 5.44, (1.788, 47.37)),
    (-49.4639, 2.1, None),
    (1125.9577, 5.44, (1.6968, 55.53)),
    (-49.1602, 3.78, (1.60342, 38.03)),  # 15
    (-86.586, 5.44, None),
    (-53.9136, 2.51, (1.51633, 64.14)),
    (-1130.4433, 28.0, None),
    (0.0, 3.0, (1.5168, 64.2)),
    (0.0, 0.4694, None),  # 20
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
