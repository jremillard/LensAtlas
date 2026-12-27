"""US9423592B2/example-1: telephoto lens, 12 elements, 100 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 100 / 1.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.5564, 8.0, (1.58913, 61.14)),  # 1
    (-353.1144, 0.3, None),
    (50.3779, 8.6, (1.497, 81.54)),
    (-190.8274, 2.21, (1.71299, 53.87)),
    (100.6451, 4.37, None),  # 5
    (1758.5215, 2.22, (1.51742, 52.43)),
    (24.2843, 9.4, (1.497, 81.54)),
    (272.0234, 1.71, None),
    (32.8432, 1.7, (1.51742, 52.43)),
    (21.7228, 8.21, None),  # 10
    (0.0, 5.58, None),  # 11: stop
    (-34.7794, 1.96, (1.48749, 70.45)),
    (22.4549, 8.55, (1.497, 81.54)),
    (-51.5312, 1.96, None),
    (57.2476, 4.89, (1.51633, 64.14)),  # 15
    (-67.3657, 0.74, None),
    (39.191, 8.13, (1.85026, 32.27)),
    (20.1195, 5.48, None),
    (-47.7619, 1.16, (1.43875, 94.93)),
    (40.6835, 5.34, None),  # 20
    (36.5819, 3.6, (1.72916, 54.68)),
    (-106.1727, 19.53, None),
    (0.0, 1.93, (1.51633, 64.14)),
    (0.0, 4.39, None),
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
