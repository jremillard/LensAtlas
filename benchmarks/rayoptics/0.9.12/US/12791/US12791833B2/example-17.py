"""US12791833B2/example-17: camera lens, 11 elements, 8.23 mm, f/5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.7572, 1.3018, (1.85478, 24.8)),  # 1
    (6.1786, 1.4509, None),
    (26.9372, 0.9998, (1.7995, 42.32)),
    (8.593, 1.2699, None),
    (42.0601, 1.0098, (1.651, 56.24)),  # 5
    (6.4719, 3.6282, (1.834, 37.17)),
    (-13.6604, 0.1002, None),
    (7.0008, 0.9999, (1.52841, 76.45)),
    (3.1793, 1.0544, None),
    (5.8076, 1.8628, (1.834, 37.16)),  # 10
    (7.6254, 1.0455, None),
    (0.0, 0.5002, None),  # 12: stop
    (-18.6385, 2.5097, (1.69931, 51.12)),
    (-5.1996, 0.0998, None),
    (23.3879, 0.9998, (1.89286, 20.36)),  # 15
    (8.367, 0.4998, None),
    (15.1456, 4.3112, (1.497, 81.54)),
    (-6.6856, 0.7498, (1.7995, 42.32)),
    (-13.0377, 3.7616, None),
    (86.5578, 2.9311, (1.497, 81.54)),  # 20
    (-15.9019, 4.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.3512, None),  # 25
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
