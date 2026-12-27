"""US9952413B2/example-3: wide-angle lens, 7 elements, 2.43 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.43 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.2703, 1.5, (1.62041, 60.29)),  # 1
    (7.3647, 2.4435, None),
    (5.6889, 1.0, (1.53112, 55.3)),
    (1.7208, 2.5, None),
    (7.4379, 2.0, (1.72825, 28.46)),  # 5
    (-28.8448, 2.0, None),
    (0.0, 0.2, None),  # 7: stop
    (-6.5627, 1.1815, (1.6336, 23.61)),
    (-62.8548, 0.2, None),
    (8.3671, 2.289, (1.603, 65.44)),  # 10
    (-4.537, 0.2, None),
    (6.7813, 2.5, (1.53112, 55.3)),
    (-3.6273, 0.2, None),
    (-4.2697, 0.9024, (2.00178, 19.32)),
    (-11.0611, 3.0177, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-6.5993745, -8.591186e-04, -2.8833981e-04, -2.56846e-05, 4.1298641e-06, 1.1928632e-06, 2.2249672e-08, -2.2210448e-08, 4.6176137e-12),
    4: (-1.053976116, -1.2433301e-03, -4.8292675e-05, -9.6864425e-06, -8.8699613e-06, -1.9275162e-06, -8.4730013e-08, -2.6071043e-08, -3.290412e-09),
    8: (9.000008, 1.8478184e-04, -2.5829554e-05, -9.7027597e-05, 1.807237e-04, 6.8700504e-05, -4.3744218e-05, 3.4279065e-05, 1.0767822e-04),
    9: (2.1637325, 7.3546893e-05, 1.9980084e-04, 1.3866345e-04, 7.1782422e-05, 1.9875168e-05, 2.9435508e-05, 1.0267295e-05, 4.5349252e-06),
    12: (-0.61606855, -1.4332845e-04, -7.5084191e-05, 2.267769e-05, 1.1011916e-05, 2.6876748e-06, 7.5835579e-07, 1.6630653e-07, 7.0067987e-08),
    13: (-2.6370641, -2.5578649e-05, 4.9990559e-04, 1.3268573e-04, -1.5343916e-05, -8.0642315e-06, -1.3199174e-07, 1.7648513e-07, 1.0880466e-08),
    14: (-0.15597637, 1.8182198e-03, 1.6043954e-04, 5.8802268e-05, 1.3904846e-05, 3.9183129e-06, -5.3007905e-07, -1.6489729e-07, -8.7907438e-08),
    15: (7.3120529, 1.8688281e-03, 6.8037532e-04, 8.8405854e-05, -7.184704e-06, -8.1256152e-06, 4.4955417e-06, 1.0110713e-06, 7.3809813e-08),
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
