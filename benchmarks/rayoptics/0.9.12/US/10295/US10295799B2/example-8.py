"""US10295799B2/example-8: miniature camera lens, 4 elements, 6.62 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.62 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.0654, 2.6, (1.90366, 31.31)),  # 1
    (6.2582, 0.4, None),
    (-12.2276, 0.6, (1.6336, 23.61)),
    (9.195, 0.3, None),
    (0.0, 0.3501, None),  # 5: stop
    (-4.0654, 0.9845, (1.53114, 55.44)),
    (-3.5571, 0.1, None),
    (2.7802, 0.9845, (1.53114, 55.44)),
    (11.1674, 0.1, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 2.4693, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (17.69507, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, -2.4545183e-04, -1.2475186e-04, -5.8858964e-05, -2.0926703e-05, -3.5933835e-06, 5.0988972e-05, -1.4833389e-04, -5.7885137e-05, 9.5788164e-05, 3.3245981e-05, -1.714632e-05, 4.553858e-06),
    4: (-13.309709, -6.073951e-03, 2.8882853e-02, 1.2903369e-02, -1.0837399e-01, 1.1880894e-01, -4.1956537e-02, -3.4619014e-04, -2.3879855e-04, -2.0440682e-04, 2.2490158e-03, -8.496248e-04, -2.7804347e-03, -2.8516694e-04, 1.7883701e-03, -1.7968101e-04, -3.5277748e-05, -4.7909828e-05, 3.2995507e-05),
    6: (-1.0, 2.7944412e-04, 2.6649555e-02, -1.1730467e-01, 1.2670214e-01, -8.0899654e-02, 6.9096025e-03, 1.185847e-02, 1.1111771e-02, 9.1430215e-03, -3.4822305e-03, -2.8821784e-02, 2.1090802e-02, -7.8381542e-03, 2.2478976e-03, -4.4269909e-04, 9.6828077e-04, 4.4083575e-04, -4.1828232e-04),
    7: (-1.0, -9.3820316e-02, -2.2743719e-03, 2.3640115e-02, 1.6481327e-02, -1.5502266e-02, 1.2035957e-03, -1.0314368e-03, -1.05044e-04, 1.3028418e-04, 2.1193123e-04, 2.4545238e-04, 1.8375402e-04, -1.9195203e-04, 1.5472907e-04, -8.2418037e-05, 1.3299131e-05, 4.585026e-06, -8.3941673e-06),
    8: (-0.79385583, -1.1513875e-01, 8.5393628e-03, 3.850654e-02, -1.9012334e-02, 1.7151986e-03, 1.9548192e-04, 4.3998188e-05, 2.5406699e-05, 1.0324973e-05, 4.5544663e-07, 2.1869788e-07, 5.9124367e-08, 2.2318569e-08, 2.5422997e-06, 4.1053268e-07, 3.0189538e-07, -8.1565031e-07, 1.5374776e-07),
    9: (-5765.4549, 7.1483837e-02, -1.0210789e-01, 3.5879472e-02, -3.1610068e-03, -9.6044759e-04, -7.902546e-05, 2.317664e-05, 1.6839075e-05, 8.057436e-06, 7.0133348e-07, -1.0654495e-07, -2.3286726e-07, -1.7763933e-07, -1.9584231e-06, 7.8007801e-09, 5.4483969e-07, 4.0231023e-07, -1.7281335e-07),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
