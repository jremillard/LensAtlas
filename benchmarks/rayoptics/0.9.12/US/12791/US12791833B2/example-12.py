"""US12791833B2/example-12: camera lens, 11 elements, 8.23 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 8.23 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.4399, 1.5357, (1.90366, 31.34)),  # 1
    (5.3606, 1.5166, None),
    (25.0814, 0.9998, (1.83481, 42.74)),
    (7.8088, 0.9351, None),
    (-128.6083, 1.0098, (1.59522, 67.73)),  # 5
    (6.0426, 3.6101, (1.83481, 42.74)),
    (-13.778, 0.0998, None),
    (12.101, 1.0, (1.497, 81.54)),
    (3.8146, 0.77, None),
    (5.4961, 2.8446, (1.8044, 39.58)),  # 10
    (8.1488, 0.8771, None),
    (0.0, 0.5001, None),  # 12: stop
    (-79.9994, 2.4253, (1.72916, 54.68)),
    (-6.6111, 0.711, None),
    (50.6792, 0.9998, (1.80809, 22.76)),  # 15
    (8.9499, 0.5001, None),
    (12.8929, 4.3404, (1.497, 81.54)),
    (-7.0602, 0.7499, (1.89286, 20.36)),
    (-11.5877, 3.202, None),
    (0.0, 2.4122, (1.89286, 20.36)),  # 20
    (-22.5663, 4.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.3552, None),  # 25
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
