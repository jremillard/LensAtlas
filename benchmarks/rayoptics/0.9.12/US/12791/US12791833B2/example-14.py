"""US12791833B2/example-14: camera lens, 11 elements, 8.23 mm, f/5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.23 / 5.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.6742, 1.4669, (1.90366, 31.34)),  # 1
    (5.465, 1.5178, None),
    (26.3763, 0.9998, (1.83481, 42.74)),
    (7.9086, 1.5039, None),
    (0.0, 1.0098, (1.59522, 67.73)),  # 5
    (6.4572, 3.3806, (1.83481, 42.74)),
    (-13.3974, 0.0999, None),
    (12.1424, 1.0, (1.497, 81.54)),
    (3.7528, 0.5855, None),
    (5.3881, 2.4982, (1.8044, 39.58)),  # 10
    (8.3634, 1.1612, None),
    (0.0, 0.5001, None),  # 12: stop
    (-79.9993, 2.4335, (1.72916, 54.68)),
    (-6.564, 0.5263, None),
    (64.7984, 0.9998, (1.80809, 22.76)),  # 15
    (8.4934, 0.5936, None),
    (13.1015, 4.3313, (1.497, 81.54)),
    (-7.0425, 0.7498, (1.89286, 20.36)),
    (-11.7808, 3.2973, None),
    (0.0, 2.4311, (1.89286, 20.36)),  # 20
    (-22.0672, 4.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.3385, None),  # 25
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
