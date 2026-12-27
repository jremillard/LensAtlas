"""US12791833B2/example-5: camera lens, 11 elements, 6.26 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 6.26 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.9692, 0.9998, (1.84666, 23.78)),  # 1
    (4.9528, 1.0469, None),
    (12.2218, 0.9998, (1.83481, 42.74)),
    (5.1113, 1.1612, None),
    (-33.9622, 1.0102, (1.497, 81.54)),  # 5
    (5.2598, 3.3392, (1.8919, 37.13)),
    (-15.629, 0.2901, None),
    (22.0313, 0.9999, (1.69895, 30.13)),
    (3.8168, 0.2557, None),
    (8.0629, 2.0573, (1.89286, 20.36)),  # 10
    (66.7109, 0.7931, None),
    (0.0, 0.4999, None),  # 12: stop
    (16.2556, 2.9857, (1.804, 46.53)),
    (-5.8824, 0.9611, None),
    (-13.8293, 1.0, (1.85896, 22.73)),  # 15
    (6.7839, 0.3092, None),
    (9.9851, 5.7409, (1.497, 81.54)),
    (-4.3747, 0.7502, (1.89286, 20.36)),
    (-7.0771, 0.2327, None),
    (19.2912, 2.5013, (1.95906, 17.47)),  # 20
    (-75.3266, 1.0, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 4.4554, None),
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
