"""US12791833B2/example-13: camera lens, 11 elements, 8.22 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.22 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4112, 1.6644, (1.89286, 20.36)),  # 1
    (5.6664, 2.042, None),
    (33.4153, 0.9999, (1.90366, 31.34)),
    (8.3568, 1.2281, None),
    (-51.5641, 1.745, (1.618, 63.32)),  # 5
    (6.8569, 4.0666, (1.804, 46.53)),
    (-14.6457, 1.2485, None),
    (9.9604, 0.9998, (1.497, 81.54)),
    (4.1088, 0.8001, None),
    (6.7383, 3.69, (1.71736, 29.52)),  # 10
    (9.3501, 0.7297, None),
    (0.0, 0.4998, None),  # 12: stop
    (0.0, 2.478, (1.755, 52.32)),
    (-6.7509, 2.3537, None),
    (0.0, 0.9998, (1.80518, 25.42)),  # 15
    (9.7538, 0.7998, None),
    (12.8123, 4.349, (1.497, 81.54)),
    (-7.0746, 0.7498, (1.80518, 25.42)),
    (-11.2523, 2.1126, None),
    (0.0, 2.4107, (1.62041, 60.29)),  # 20
    (-22.6096, 4.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.3786, None),  # 25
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
