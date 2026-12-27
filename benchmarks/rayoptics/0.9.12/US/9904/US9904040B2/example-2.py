"""US9904040B2/example-2: telephoto lens, 11 elements, 87.029 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 87.029 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (161.39134, 4.2, (1.51633, 64.14)),  # 1
    (18334.01582, 1.5, None),
    (79.87877, 8.0, (1.497, 81.61)),
    (-334.84103, 0.15, None),
    (53.69107, 7.26, (1.53775, 74.7)),  # 5
    (-181.44026, 3.0, (1.738, 32.26)),
    (104.94116, 10.0, None),
    (0.0, 4.0, None),  # 8: stop
    (-93.44318, 2.86, (1.92286, 20.88)),
    (-55.16805, 1.5, (1.59522, 67.73)),  # 10
    (39.06673, 19.25, None),
    (693.40515, 4.0, (1.53775, 74.7)),
    (-59.94664, 3.0, None),
    (72.0074, 10.01, (1.804, 46.58)),
    (-41.87081, 1.35, (1.6727, 32.1)),  # 15
    (30.01643, 6.349, None),
    (36.10244, 7.2, (1.804, 46.58)),
    (-2613.83832, 7.038, None),
    (195.53579, 1.35, (1.51633, 64.14)),
    (39.48731, 18.0, None),  # 20
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 2.009278, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
