"""US12791833B2/example-10: camera lens, 12 elements, 8.22 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.672, 1.0075, (1.85478, 24.8)),  # 1
    (4.9567, 1.1703, None),
    (12.2517, 1.0002, (1.8515, 40.78)),
    (5.2603, 1.4075, None),
    (-20.3539, 1.0101, (1.53172, 48.84)),  # 5
    (5.7458, 3.5082, (1.8919, 37.13)),
    (-12.5565, 0.0998, None),
    (14.3596, 0.9998, (1.56732, 42.82)),
    (3.9194, 0.2482, None),
    (5.6596, 1.8957, (1.95375, 32.32)),  # 10
    (12.1285, 1.2072, None),
    (0.0, 0.4998, None),  # 12: stop
    (30.6099, 2.3132, (1.755, 52.32)),
    (-7.168, 0.1, None),
    (0.0, 1.0001, (1.80518, 25.42)),  # 15
    (7.3768, 2.668, None),
    (12.3007, 5.4697, (1.43875, 94.66)),
    (-5.6242, 0.7498, (1.94595, 17.98)),
    (-9.1013, 0.0998, None),
    (-19.7792, 0.7498, (1.94595, 17.98)),  # 20
    (-33.4034, 0.8956, None),
    (25.7206, 2.8218, (1.94595, 17.98)),
    (-36.0906, 0.0, None),
    (0.0, 2.0, (1.51633, 64.14)),
    (0.0, 3.8526, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
