"""US9494770B2/example-3: wide-angle lens, 8 elements, 4.99 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 4.99 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.4933, 1.2, (1.497, 81.54)),  # 1
    (7.716, 1.43, None),
    (6.9186, 2.84, (1.84666, 23.88)),
    (5.3815, 4.67, None),
    (421.8504, 4.05, (1.51742, 52.43)),  # 5
    (6.2057, 1.42, None),
    (13.0509, 3.0, (1.84666, 23.88)),
    (-24.3056, 1.11, None),
    (0.0, 0.8, None),  # 9: stop
    (28.2334, 2.32, (1.804, 46.58)),  # 10
    (-4.3799, 0.3, (1.84666, 23.88)),
    (14.6644, 1.38, None),
    (-130.6139, 1.92, (1.83481, 42.73)),
    (-9.3501, 0.8, None),
    (12.5845, 4.0, (1.83481, 42.73)),  # 15
    (-54.7538, 0.67, None),
    (0.0, 1.06, (1.51633, 64.14)),
    (0.0, 4.52, None),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
