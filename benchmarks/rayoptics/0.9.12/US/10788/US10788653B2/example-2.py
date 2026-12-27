"""US10788653B2/example-2: telephoto lens, 11 elements, 48.503 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 48.503 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (25.47686, 4.092, (1.72551, 55.22)),  # 1
    (261.86195, 0.2, None),
    (19.99278, 2.292, (1.84399, 23.12)),
    (27.90409, 1.045, (1.54686, 53.35)),
    (11.34321, 5.271, None),  # 5
    (0.0, 5.827, None),  # 6: stop
    (-13.79559, 1.317, (1.82324, 23.84)),
    (42.11701, 5.017, (1.497, 81.54)),
    (-22.86594, 2.875, None),
    (-74.51508, 2.908, (1.82996, 44.51)),  # 10
    (-23.92404, 0.2, None),
    (170.0904, 2.257, (1.76358, 51.64)),
    (-81.78636, 0.2, None),
    (41.09769, 3.049, (1.74595, 53.41)),
    (-103.05031, 1.675, None),  # 15
    (69.71212, 1.0, (1.85001, 37.48)),
    (13.28087, 4.388, None),
    (103.15745, 2.702, (1.85001, 22.5)),
    (-83.40264, 10.041, None),
    (-20.56924, 6.0, (1.83313, 44.69)),  # 20
    (-16.89828, 10.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 7.047, None),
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
