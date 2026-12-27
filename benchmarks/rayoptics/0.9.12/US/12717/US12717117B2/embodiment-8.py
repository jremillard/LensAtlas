"""US12717117B2/embodiment-8: miniature camera lens, 6 elements, 3.43 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.43 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.5974, 0.2, (1.545, 56.1)),  # 1
    (1.7459, 0.869, None),
    (0.0, -0.032, None),  # 3: stop
    (11.5329, 0.862, (1.544, 56)),
    (-2.3048, 0.1, None),  # 5
    (0.0, 4.2, (1.803, 46.8)),
    (0.0, 0.45, None),
    (5.9971, 0.26, (1.686, 18.4)),
    (2.2047, 0.11, None),
    (2.9424, 1.691, (1.544, 56)),  # 10
    (-39.9835, 0.108, None),
    (0.0, 0.992, None),
    (3.3224, 1.703, (1.544, 56)),
    (-2.8481, 0.15, None),
    (1.7341, 0.43, (1.544, 56)),  # 15
    (0.9235, 0.957, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.194, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (89.7485, 4.503989e-03, -3.2306454e-02, 1.0583143e-02, 1.2575288e-02, -1.8091539e-02, 9.1450746e-03, -1.7168051e-03, 0.0, 0.0, 0.0, 0.0),
    2: (-4.77219, 1.3495494e-01, -4.6906433e-02, -7.9897628e-02, 2.4679526e-01, -2.8907687e-01, 1.702256e-01, -3.9736293e-02, 0.0, 0.0, 0.0, 0.0),
    4: (60.726, -1.8201814e-03, 3.0930461e-02, -1.4296889e-01, 3.7260584e-01, -5.3662495e-01, 4.0584795e-01, -1.2466622e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-0.940128, -1.3140712e-02, -2.971762e-03, 9.239382e-03, -1.9826974e-02, 2.1440946e-02, -1.0901236e-02, 2.373899e-03, 0.0, 0.0, 0.0, 0.0),
    8: (-90.0, -4.9374239e-02, 8.9067248e-02, -7.3072334e-02, 1.9329144e-02, 1.3671452e-02, -1.5475707e-02, 7.16929e-03, -1.9328606e-03, 3.1454439e-04, -2.8777868e-05, 1.1413424e-06),
    9: (-7.55487, -7.0874265e-02, 1.5423997e-01, -1.6163815e-01, 1.0308075e-01, -4.3236507e-02, 1.2209165e-02, -2.3036738e-03, 2.788863e-04, -1.961353e-05, 6.0980843e-07, 0.0),
    10: (-10.0351, 1.033283e-02, 2.6824235e-03, -1.2639835e-02, 1.0788169e-02, -4.8092918e-03, 1.3036299e-03, -2.234243e-04, 2.3796652e-05, -1.44431e-06, 3.8299725e-08, 0.0),
    11: (-90.0, 2.3071967e-02, -4.4095999e-02, 2.3097884e-02, -7.3839159e-03, 1.5573376e-03, -2.0889896e-04, 1.5916031e-05, -5.1234466e-07, -1.2679598e-10, 0.0, 0.0),
    13: (-11.3864, 6.7437602e-02, -3.7109681e-02, 1.4944683e-02, -5.0994306e-03, 1.2349793e-03, -1.8988765e-04, 1.7641787e-05, -9.0825763e-07, 1.9914894e-08, 0.0, 0.0),
    14: (-6.31926, 5.4832792e-02, -2.1088531e-02, 2.8305062e-03, -2.7333022e-04, 2.1338881e-04, -8.7622086e-05, 1.7959069e-05, -2.0161618e-06, 1.1778101e-07, -2.790534e-09, 0.0),
    15: (-1.3962, -1.2566706e-01, 3.1840275e-02, -1.0257804e-02, 3.9326353e-03, -9.8867472e-04, 1.4683487e-04, -1.2579147e-05, 5.6666183e-07, -9.4162589e-09, -6.2209496e-11, 0.0),
    16: (-1.78236, -1.2298843e-01, 4.2350754e-02, -1.3546591e-02, 3.5350551e-03, -6.0762633e-04, 6.3241082e-05, -3.6393578e-06, 8.9063687e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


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
