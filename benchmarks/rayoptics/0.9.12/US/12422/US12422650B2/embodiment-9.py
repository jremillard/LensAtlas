"""US12422650B2/embodiment-9: miniature camera lens, 5 elements, 2.2 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.2 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.2247, 1.147, (1.545, 56.1)),  # 1
    (-1.4451, 0.05, None),
    (0.0, 0.01, None),  # 3: stop
    (0.0, 2.0, (1.945, 17.9)),
    (0.0, 0.1, None),  # 5
    (0.0, 0.03, None),
    (1.9825, 0.884, (1.544, 56)),
    (-2.1699, -0.28, None),
    (0.0, 0.383, None),
    (-6.6004, 0.85, (1.66, 20.4)),  # 10
    (10.9933, 0.329, None),
    (-0.8493, 0.434, (1.566, 37.4)),
    (-0.6753, 0.07, None),
    (-9.551, 0.3, (1.686, 18.4)),
    (2.6221, 0.34, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (-7.83195, -4.2584496e-01, 9.1924453e-01, -1.7939212e+00, 2.7726573e+00, -2.9664501e+00, 1.9628353e+00, -6.7468447e-01, 7.6509584e-02, 0.0, 0.0),
    2: (-9.31603, -2.9334832e-01, 6.3934422e-01, -1.3409251e+00, 2.50104e+00, -3.5993241e+00, 3.4775901e+00, -1.8402214e+00, 3.4015013e-01, 0.0, 0.0),
    7: (0.856831, 4.331863e-02, -6.2900157e-02, 1.4560253e-01, -3.8586064e-01, 5.8001143e-01, -4.9551334e-01, 2.1774168e-01, -2.6652457e-02, -8.1362537e-03, 0.0),
    8: (1.46379, -1.1911074e-01, 3.0009414e-01, 5.9634105e-03, -1.2276856e+00, 2.9699307e+00, -3.6076993e+00, 2.5129063e+00, -9.5827071e-01, 1.5416271e-01, 0.0),
    10: (-90.0, -2.5985494e-01, 1.1468238e-02, 1.9595623e+00, -8.5137924e+00, 1.9976507e+01, -2.8489447e+01, 2.5544031e+01, -1.41322e+01, 4.3994917e+00, -5.8503693e-01),
    11: (19.9291, 1.5275507e-01, -1.3638044e+00, 9.6038737e+00, -3.4862679e+01, 7.6562168e+01, -1.1061802e+02, 1.0618358e+02, -6.392267e+01, 2.1386751e+01, -2.9922489e+00),
    12: (-6.58286, 1.3312904e-01, -2.7517365e+00, 2.6984024e+01, -1.0815939e+02, 2.5953959e+02, -4.123357e+02, 4.3440153e+02, -2.8877379e+02, 1.0875982e+02, -1.7593951e+01),
    13: (-7.42792, -1.7180862e+00, 7.7257136e+00, -2.3315703e+01, 6.5063054e+01, -1.320396e+02, 1.7496603e+02, -1.4790174e+02, 7.7330885e+01, -2.2925977e+01, 2.9657916e+00),
    14: (-89.9988, -1.304956e+00, -4.5669625e-02, 1.526896e+01, -5.1557196e+01, 9.3502803e+01, -1.0712069e+02, 7.9527476e+01, -3.7172941e+01, 9.9627795e+00, -1.1696543e+00),
    15: (-89.9969, -9.4140723e-01, 1.1680368e+00, 1.0518532e+00, -4.7341206e+00, 6.8729111e+00, -5.733517e+00, 2.9150571e+00, -8.7462062e-01, 1.3962082e-01, -9.0293142e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
