"""US8830591B2/example-6: miniature camera lens, 6 elements, 1 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 107.711
STOP = 1  # not given in the patent
EPD = 1 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.432, 0.106, (1.53389, 56)),  # 1: stop
    (0.528, 0.2847, None),
    (0.9984, 0.2633, (1.58312, 30.2)),
    (-2.7953, 0.48, None),
    (-4.7972, 0.3142, (1.83501, 44.5)),  # 5
    (-0.9401, 0.0424, None),
    (-0.9817, 0.106, (1.82271, 23.9)),
    (3.689, 0.0424, None),
    (1.8863, 0.4898, (1.53389, 56)),
    (-0.8502, 1.6962, None),  # 10
    (1.4967, 0.4241, (1.53114, 55.4)),
    (0.0, 0.0424, None),
    (0.0, 0.1484, (1.52308, 58.6)),
    (0.0, -0.003187, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-1.0, 1.3206e-01, 3.0753e-02, -5.0061e-01, 3.1247e-01, 4.6334e-01, 5.8156e-01, 2.6439e-01, -2.2947e-01, -1.3865e+00, -1.5463e+00, 5.4281e-03, 8.827e-01, -2.1635e-01, 1.2682e+00, -3.2188e+00, -8.6569e-01, 5.3779e+00, 1.863e+00),
    2: (-1.0, 1.2406e-01, -3.6044e-01, -5.7254e-01, -1.5116e+00, 1.162e+00, 2.266e+00, 1.3792e+00, 2.3638e-04, -7.7699e-01, -2.0837e+00, -1.885e+00, -2.1697e+00, -1.5354e+00, -1.2963e-01, 1.8619e+00, -5.0636e-01, 6.1544e+00, -1.0695e+00),
    3: (-1.0, -2.9339e-03, 1.8753e-01, 3.0068e-01, -3.8426e-01, 2.4451e-01, 3.9222e-01, -5.9686e-01, -8.9912e-01, -2.0618e+00, -1.0414e+00, -9.5783e-01, 5.9621e-01, 1.1103e+00, 3.2552e+00, 2.8098e+00, 2.4917e+00, 5.1348e-01, -4.6167e+00),
    4: (-1.0, -3.8254e-02, 7.0447e-01, 3.3887e-02, -2.2136e-01, 9.0904e-01, 2.6638e+00, 1.9889e+00, -2.0771e+00, -3.9098e+00, -4.6206e+00, -3.6804e+00, -2.4795e+00, -7.0436e-01, 1.2268e+00, 3.235e+00, 4.5047e+00, 4.8395e+00, 5.2234e+00),
    9: (-1.0, -6.4998e-02, 2.2922e-01, -7.524e-01, 3.3056e-01, 8.6944e-01, -1.4172e-01, -1.0441e+00, -1.0649e+00, 1.2708e-01, 1.7854e+00, 1.8824e+00, 1.5573e+00, 1.3351e+00, -6.0261e-02, -1.2463e+00, -3.8005e+00, -4.407e+00, 1.1493e+00),
    10: (-1.0, 2.3412e-02, -2.5927e-01, 7.653e-01, -1.0116e+00, 1.9895e-01, 4.462e-02, 4.7774e-02, -2.3448e-01, 5.1079e-01, 6.8805e-01, 8.7346e-01, 5.5944e-01, -2.4756e-02, -1.4744e+00, -1.0095e+00, -8.4202e-01, 1.4651e-01, 2.1899e+00),
    11: (-1.25398, 0.0, -3.3756e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
