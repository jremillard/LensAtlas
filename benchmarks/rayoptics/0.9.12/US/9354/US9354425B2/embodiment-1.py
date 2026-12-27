"""US9354425B2/embodiment-1: wide-angle lens, 4 elements, 0.74 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.74 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.359, 0.3, (1.613, 59)),  # 1
    (1.114, 0.725, None),
    (-2.18, 0.74, (1.64, 23.3)),
    (-1.536, 0.17, None),
    (0.0, 0.22, None),  # 5: stop
    (1.198, 0.847, (1.535, 55.7)),
    (-0.645, 0.111, None),
    (-0.337, 0.471, (1.634, 23.8)),
    (-0.446, 0.1, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.0866, -1.5939e-02, 1.3334e-02, -7.3368e-03, 1.5827e-03, 0.0, 0.0, 0.0),
    2: (0.88882, -3.0738e-01, 1.3359e-01, 7.8721e-01, -1.5876e+00, 0.0, 0.0, 0.0),
    3: (-2.1991, -1.7926e-01, 1.8236e+00, -1.0315e+01, 1.4305e+01, -3.2235e-01, 3.2946e+00, -3.0956e+00),
    4: (-80.022, -2.0696e+00, 1.0438e+01, -3.943e+01, 4.5976e+01, 0.0, 0.0, 0.0),
    6: (-2.005, -3.9002e-01, -1.3809e+01, 3.2341e+02, -5.2182e+03, 4.6528e+04, -2.0833e+05, 3.6492e+05),
    7: (-0.62863, -1.031e+00, -2.1711e+00, -3.3906e+01, 4.8727e+02, -2.157e+03, 4.4202e+03, -3.6676e+03),
    8: (-1.2355, -7.911e-01, 1.3846e+01, -1.0165e+02, 5.0853e+02, -1.3587e+03, 1.7294e+03, -8.3694e+02),
    9: (-3.3466, -2.2144e+00, 1.4151e+01, -3.0438e+01, 2.7071e+01, 1.3448e+01, -5.6235e+01, 3.9481e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
