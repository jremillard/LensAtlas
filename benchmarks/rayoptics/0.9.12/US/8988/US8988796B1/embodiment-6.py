"""US8988796B1/embodiment-6: miniature camera lens, 4 elements, 1.27 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.27 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.393, 0.28, (1.544, 55.9)),  # 1
    (-16.057, 0.017, None),
    (0.0, 0.044, None),  # 3: stop
    (-30.373, 0.755, (1.544, 55.9)),
    (-0.468, 0.121, None),  # 5
    (-0.246, 0.24, (1.639, 23.5)),
    (-0.594, 0.03, None),
    (0.639, 0.522, (1.53, 55.8)),
    (2.521, 0.4, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.073, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (1.7241, 2.141e-01, -2.381e-01, 2.3555e+01, -2.5034e+02, 1.4357e+03, -4.2381e+03, 4.9589e+03),
    2: (-89.754, 1.4516e+00, -1.0826e+01, 1.9495e+02, -5.178e+02, -5.7593e+04, 9.2351e+05, -4.2045e+06),
    4: (-90.0, 1.5168e-01, 4.8929e+00, -3.2116e+01, -2.6801e+03, 4.6579e+04, -3.3256e+05, 9.0327e+05),
    5: (-0.75923, -5.4982e-01, 2.0791e+00, 8.2787e-01, -1.4893e+02, 1.0534e+03, -3.0936e+03, 3.3098e+03),
    6: (-0.99704, 2.9255e+00, -2.4852e+00, -5.7718e+01, 6.7135e+02, -3.0733e+03, 6.678e+03, -5.6393e+03),
    7: (-3.7851, -1.36e+00, 5.5927e+00, -1.8755e+01, 7.3016e+01, -1.6937e+02, 1.9522e+02, -8.6932e+01),
    8: (-0.73474, -1.2133e+00, 3.0817e+00, -1.0034e+01, 1.9498e+01, -2.1549e+01, 1.259e+01, -3.051e+00),
    9: (-2.0751, 1.826e+00, -5.9653e+00, 9.6816e+00, -9.2466e+00, 5.1894e+00, -1.576e+00, 1.9769e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
