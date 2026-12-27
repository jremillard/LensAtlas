"""US7079325B2/example-1: camera lens, 8 elements, 1 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (47.437, 0.237, (1.7725, 49.77)),  # 1
    (1.45, 0.522, None),
    (0.0, 1.494, (1.84666, 23.82)),
    (0.0, 0.368, None),
    (-2.299, 0.19, (1.7545, 51.57)),  # 5
    (2.255, 0.524, (1.83649, 41.22)),
    (-2.783, 3.183, None),
    (0.0, 0.024, None),  # 8: stop
    (1.66, 0.324, (1.522, 52.2)),
    (28.521, 0.48, None),  # 10
    (11.947, 0.19, (1.84937, 35.51)),
    (1.301, 0.497, (1.48749, 70.44)),
    (-2.45, 0.639, None),
    (-1.705, 0.19, (1.84666, 23.82)),
    (-2.363, 0.024, None),  # 15
    (8.346, 0.402, (1.522, 52.2)),
    (-2.413, 1.837, None),
    (0.0, 0.356, (1.5168, 64.2)),
    (0.0, 0.119, None),
    (0.0, 0.142, (1.5168, 64.2)),  # 20
    (0.0, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.018e-01, -5.144e-02, 2.054e-02, -3.549e-03),
    2: (0.0, 1.096e-01, -1.567e-03, -2.116e-02, 3.252e-02),
    9: (0.0, -2.208e-02, 2.277e-02, -5.647e-02, -3.952e-02),
    10: (0.0, -1.588e-03, 3.355e-02, -9.916e-02, -4.677e-03),
    16: (0.0, -8.225e-03, -1.018e-03, 2.186e-03, 2.652e-02),
    17: (0.0, -2.59e-04, -5.065e-03, 7.609e-03, 2.432e-02),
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
