"""US11287609B2/embodiment-2: miniature camera lens, 7 elements, 4.728 mm, f/1.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.728 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (3.051, 0.377, (2.1584, 50.73)),
    (4.045, 0.025, None),
    (2.535, 0.313, (1.5468, 55.81)),
    (3.061, 0.498, None),  # 5
    (11.274, 0.344, (1.71, 30.24)),
    (4.992, 0.043, None),
    (25.911, 1.339, (1.5468, 55.81)),
    (5.514, 0.018, None),
    (3.495, 0.39, (1.6407, 23.82)),  # 10
    (2.168, 0.018, None),
    (2.05, 0.516, (1.5462, 55.82)),
    (7.586, 0.018, None),
    (1.431, 0.938, (1.5363, 55.69)),
    (1.758, 0.537, None),  # 15
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.988, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.63165, -6.58e-03, -2.08e-03, -5.8e-05, 8.54e-04, -8.2e-04, 1.61e-04, -3.7e-06),
    3: (-8.7268, -3.086e-02, 3.2297e-02, -1.896e-02, 5.548e-03, -1.31e-03, 3.42e-04, -4.5e-05),
    4: (1.9252, -8.712e-02, 5.8763e-02, -3.389e-02, 1.0035e-02, -4.42e-03, 1.427e-03, -3e-05),
    5: (4.2744, -1.311e-02, -3.871e-02, 6.3345e-02, -9.646e-02, 7.2306e-02, -2.981e-02, 5.124e-03),
    6: (-112.49, -8.867e-02, 6.5529e-02, -1.5385e-01, 1.7492e-01, -1.1126e-01, 3.7195e-02, -4.48e-03),
    7: (-47.062, -6.255e-02, 1.0516e-01, -1.884e-01, 1.7756e-01, -9.564e-02, 3.0262e-02, -4.24e-03),
    8: (273.93, -3.534e-02, 9.4405e-02, -1.1091e-01, 6.5194e-02, -1.806e-02, 2.185e-03, -9.8e-05),
    9: (-1232.8, -1.1924e-01, 4.5889e-02, -2.924e-02, 1.0717e-02, 6.42e-04, -1.48e-03, 2.82e-04),
    10: (-280.22, -2.216e-02, -2.385e-02, 3.9223e-02, -4.023e-02, 1.8156e-02, -3.75e-03, 3.02e-04),
    11: (-17.716, -1.0312e-01, 5.2545e-02, 1.4551e-02, -3.153e-02, 1.3859e-02, -2.57e-03, 1.78e-04),
    12: (-6.0725, 2.4421e-02, -1.0216e-01, 8.811e-02, -4.008e-02, 9.436e-03, -1.11e-03, 5.33e-05),
    13: (-172.66, 7.8878e-02, -1.2327e-01, 7.4083e-02, -2.453e-02, 4.555e-03, -4.4e-04, 1.7e-05),
    14: (-4.0804, -1.6099e-01, 4.7083e-02, -4.81e-03, -1.7e-04, 8.28e-05, -6.8e-06, 1.85e-07),
    15: (-2.0213, -1.022e-01, 3.582e-02, -8.06e-03, 1.126e-03, -9.3e-05, 4.2e-06, -7.9e-08),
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
print(json.dumps(out))
