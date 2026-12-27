"""US9612426B2/example-2: camera lens, 11 elements, 1 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.510284, 0.0471, (1.84666, 23.83)),  # 1
    (-22.964618, 0.0013, None),
    (0.521578, 0.1157, (1.59522, 67.74)),
    (2.125656, 0.0021, None),
    (0.495629, 0.1146, (1.48749, 70.23)),  # 5
    (0.547421, 0.0359, None),
    (1.823497, 0.016, (1.71736, 29.52)),
    (0.277157, 0.0571, None),
    (0.287194, 0.0848, (1.59522, 67.74)),
    (-1.507941, 0.014, (1.673, 38.15)),  # 10
    (0.287233, 0.0846, None),
    (0.0, 0.0707, None),  # 12: stop
    (-0.356522, 0.0141, (1.84666, 23.83)),
    (1.517753, 0.0547, (1.92286, 20.88)),
    (-0.486478, 0.1311, None),  # 15
    (2.593858, 0.0755, (1.7725, 49.6)),
    (-0.666995, 0.0137, None),
    (0.935655, 0.1045, (1.618, 63.33)),
    (-0.471395, 0.0201, (1.62004, 36.26)),
    (1.812877, 0.3918, None),  # 20
    (0.0, 0.0133, (1.5168, 64.2)),
    (0.0, 0.0027, None),
    (0.0, 0.0173, (1.5168, 64.2)),
    (0.0, 0.0768, None),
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
print(json.dumps(out))
