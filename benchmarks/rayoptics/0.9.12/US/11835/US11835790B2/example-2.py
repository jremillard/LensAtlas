"""US11835790B2/example-2: camera lens, 19 elements, 35.76 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 35.76 / 1.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-243.304, 3.0, (1.48749, 70.2)),  # 1
    (30.394, 8.01, None),
    (125.03, 6.06, (1.883, 40.8)),
    (-164.273, 4.92, None),
    (-46.678, 2.2, (1.57501, 41.5)),  # 5
    (73.533, 12.37, (1.883, 40.8)),
    (-71.171, 5.8, None),
    (-43.459, 2.5, (1.6727, 32.1)),
    (-2116.35, 0.2, None),
    (73.937, 6.51, (1.83481, 42.7)),  # 10
    (-125.281, 11.4, None),
    (374.914, 4.5, (1.90043, 37.4)),
    (-74.077, 0.87, None),
    (-89.448, 5.74, (1.53775, 74.7)),
    (-31.579, 1.8, (1.66565, 35.6)),  # 15
    (-137.953, 0.2, None),
    (0.0, 4.59, None),  # 17: stop
    (-46.163, 1.2, (1.66565, 35.6)),
    (21.459, 1.0, (1.60401, 20.8)),
    (22.576, 12.74, (1.59522, 67.7)),  # 20
    (-52.156, 1.2, None),
    (-39.117, 1.5, (1.66565, 35.6)),
    (-78.75, 0.2, None),
    (55.14, 7.75, (1.95375, 32.3)),
    (-62.638, 0.2, None),  # 25
    (-106.367, 5.16, (1.603, 65.4)),
    (-34.5, 1.5, (1.6398, 34.5)),
    (184.058, 0.79, None),
    (628.441, 1.5, (1.6727, 32.1)),
    (29.606, 4.84, (1.95375, 32.3)),  # 30
    (41.683, 3.4, None),
    (69.868, 4.29, (1.854, 40.4)),
    (-294.048, 18.0, None),
    (0.0, 1.3, (1.559, 60)),
    (0.0, 0.66, None),  # 35
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.65538e-06, -4.91395e-10, 8.01708e-13, 0.0),
    2: (0.0, -3.13244e-06, -2.68424e-09, -5.37804e-13, 0.0),
    32: (0.0, -7.04416e-06, -1.14087e-08, -1.16799e-10, 3.26239e-13),
    33: (0.0, 1.94361e-06, -1.13739e-08, -9.55862e-11, 3.14967e-13),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 33, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[32:-1])
)
print(json.dumps(out))
