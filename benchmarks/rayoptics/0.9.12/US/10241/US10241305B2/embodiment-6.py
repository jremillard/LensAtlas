"""US10241305B2/embodiment-6: miniature camera lens, 6 elements, 3.77 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.77 / 1.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.467, None),  # 1: stop
    (1.625, 0.611, (1.545, 56.1)),
    (5.484, 0.26, None),
    (5.505, 0.23, (1.66, 20.4)),
    (2.541, 0.185, None),  # 5
    (4.533, 0.475, (1.544, 56)),
    (-11.301, 0.097, None),
    (-10.997, 0.444, (1.66, 20.4)),
    (8.327, 0.213, None),
    (5.016, 0.607, (1.614, 26)),  # 10
    (-1.692, 0.231, None),
    (-12.801, 0.32, (1.584, 28.2)),
    (1.204, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.561, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41079, 1.1506e-02, 1.314e-02, -7.3636e-04, 1.3288e-03, 3.8008e-03, -1.6514e-04, 0.0),
    3: (-33.563, -2.126e-02, 4.5367e-03, 1.1012e-01, -2.2093e-01, 1.9586e-01, -6.8723e-02, 0.0),
    4: (-86.34, -2.3663e-01, 1.9258e-01, 3.1058e-02, -2.0651e-01, 1.694e-01, -5.8324e-02, 0.0),
    5: (-12.098, -2.4075e-01, 2.2517e-01, -1.0012e-01, 1.0429e-01, -1.3503e-01, 5.9224e-02, 0.0),
    6: (-9.0967, -6.9754e-02, -9.7669e-02, 1.7092e-02, 1.8046e-01, -2.2469e-01, 8.0566e-02, 0.0),
    7: (72.757, -9.65e-02, -3.3088e-02, -5.5412e-02, 2.8369e-01, -2.865e-01, 8.5033e-02, 0.0),
    8: (51.291, -2.786e-01, 3.6712e-01, -7.6254e-01, 1.5183e+00, -1.6745e+00, 9.175e-01, -2.0276e-01),
    9: (-90.0, -2.6633e-01, 1.3029e-01, -8.4354e-02, 1.991e-01, -2.2615e-01, 1.123e-01, -2.0184e-02),
    10: (-8.2036, -2.4576e-02, -1.0366e-01, -1.6681e-01, 3.9992e-01, -3.2285e-01, 1.196e-01, -1.6817e-02),
    11: (-7.5595, 1.7414e-01, -3.0026e-01, 1.3146e-01, 1.6032e-02, -2.5694e-02, 6.5651e-03, -5.5051e-04),
    12: (-45.348, -2.0867e-01, -6.0233e-02, 1.2711e-01, -4.9434e-02, 7.7273e-03, -3.729e-04, -1.1226e-05),
    13: (-7.2055, -1.9277e-01, 1.2088e-01, -5.0496e-02, 1.3798e-02, -2.4028e-03, 2.3573e-04, -9.6355e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
