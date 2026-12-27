"""US12791833B2/example-8: camera lens, 12 elements, 8.22 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.0965, 0.9998, (1.85478, 24.8)),  # 1
    (5.1448, 1.1153, None),
    (14.1546, 1.0002, (1.8515, 40.78)),
    (5.1248, 1.3805, None),
    (-25.4822, 1.0101, (1.53172, 48.84)),  # 5
    (5.6775, 3.4337, (1.8919, 37.13)),
    (-12.3436, 0.0998, None),
    (14.9133, 0.9998, (1.56732, 42.82)),
    (4.0452, 0.2824, None),
    (5.5021, 1.9488, (1.95375, 32.32)),  # 10
    (12.3319, 1.033, None),
    (0.0, 0.4998, None),  # 12: stop
    (27.0512, 2.3447, (1.755, 52.32)),
    (-7.6511, 0.1001, None),
    (-69.1813, 1.0001, (1.80518, 25.42)),  # 15
    (6.8786, 1.5855, None),
    (9.1019, 6.8574, (1.43875, 94.66)),
    (-5.0449, 0.7502, (1.94595, 17.98)),
    (-8.8673, 0.1001, None),
    (-22.2572, 0.7498, (1.497, 81.54)),  # 20
    (-40.5002, 0.7771, None),
    (28.1326, 2.873, (1.94595, 17.98)),
    (-30.5728, 0.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.0, (1.51633, 64.14)),  # 25
    (0.0, 3.4865, None),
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
