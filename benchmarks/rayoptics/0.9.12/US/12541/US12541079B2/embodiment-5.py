"""US12541079B2/embodiment-5: miniature camera lens, 3 elements, 1.13 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.13 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.005, None),  # 1: stop
    (1.2542, 0.429, (1.634, 20.4)),
    (-1.4775, 0.261, None),
    (-0.3032, 0.22, (1.634, 20.4)),
    (-0.3837, 0.035, None),  # 5
    (1.343, 0.485, (1.634, 20.4)),
    (1.7397, 0.047, None),
    (0.0, 0.15, (1.508, 64.2)),
    (0.0, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.3147, -4.5984355e-01, -2.0764716e+00, 3.0191641e+00, -1.4969229e+01, -3.7702398e+02, 8.7561475e+02, 0.0),
    3: (0.270491, -8.261682e-01, -1.4125353e+00, -2.5613596e+00, 1.849635e+01, -3.7273536e+01, 3.8382176e+00, 0.0),
    4: (-1.0, 8.2337943e-01, 3.5884952e+01, -4.2864011e+02, 2.7803678e+03, -1.0172553e+04, 1.9932183e+04, -1.6226012e+04),
    5: (-1.0, 1.4123476e+00, 1.0055916e+01, -1.0944189e+02, 5.6828497e+02, -1.6242918e+03, 2.3557555e+03, -1.2932304e+03),
    6: (-0.187777, -1.7004994e-01, 1.0890507e-01, -2.7796231e+01, 1.0607285e+02, -5.5807917e+01, -6.7605637e+02, 9.5247563e+02),
    7: (-3.26301, -1.8284658e+00, 1.164257e+01, -5.8554631e+01, 1.5960312e+02, -2.5176559e+02, 2.0841742e+02, -6.3524748e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
