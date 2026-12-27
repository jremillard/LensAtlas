"""US12379572B2/example-1: telephoto lens, 17 elements, 290.922 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 290.922 / 2.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (203.57988, 8.25, (1.48749, 70.44)),  # 1
    (0.0, 50.0, None),
    (208.18521, 6.25, (1.48749, 70.44)),
    (0.0, 37.5, None),
    (86.53083, 9.566, (1.437, 95.1)),  # 5
    (-526.58055, 2.0, (1.7495, 35.33)),
    (230.81824, 5.672, None),
    (37.25124, 9.048, (1.437, 95.1)),
    (74.17008, 1.278, (1.65412, 39.68)),
    (34.47194, 10.389, None),  # 10
    (-316.12993, 1.26, (1.7888, 28.43)),
    (87.73991, 4.14, (1.92286, 20.88)),
    (710.52711, 22.34, None),
    (74.22574, 4.396, (1.48749, 70.44)),
    (0.0, 18.095, None),  # 15
    (59.76965, 2.942, (1.86966, 20.02)),
    (186.06475, 1.01, (1.7495, 35.33)),
    (32.43849, 1.407, None),
    (60.90904, 1.5, (1.92119, 23.96)),
    (32.46815, 2.997, (1.497, 81.61)),  # 20
    (203.0727, 1.567, None),
    (0.0, 1.5, None),  # 22: stop
    (144.84558, 3.036, (1.80518, 25.46)),
    (-38.36255, 1.0, (1.8061, 40.73)),
    (44.42132, 2.069, None),  # 25
    (-90.79207, 1.0, (1.92286, 20.88)),
    (-249.79102, 23.037, None),
    (77.33599, 3.75, (1.8707, 40.73)),
    (-145.11248, 42.744, None),
    (0.0, 2.85, (1.5168, 64.2)),  # 30
    (0.0, 2.383, None),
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
