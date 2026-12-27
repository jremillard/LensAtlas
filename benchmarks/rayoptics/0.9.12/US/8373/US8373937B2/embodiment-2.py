"""US8373937B2/embodiment-2: miniature camera lens, 2 elements, 1.96 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.96 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.127, None),  # 1: stop
    (0.51129, 0.344, (1.544, 55.9)),
    (1.06601, 0.332, None),
    (-1.18992, 0.673, (1.634, 23.8)),
    (-1.96262, 0.3, None),  # 5
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0102842, -4.95418e-02, 4.14473e+00, -9.25889e+00, -2.16113e+02, 2.63336e+03, -7.05992e+03, 1.72901e+03),
    3: (8.54454, 4.80407e-01, -1.38709e+01, 1.62786e+02, -1.96302e+02, -9.37811e+03, 4.97092e+04, -4.01151e+03),
    4: (10.0, 2.00069e-01, -3.08483e+01, 3.24484e+02, -9.13241e+02, -1.00177e+04, 5.16904e+04, -4.69971e+04),
    5: (0.0667736, -4.87595e-01, 5.12086e+00, -4.54919e+01, 1.94474e+02, -4.49499e+02, 5.33268e+02, -2.57215e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4}  # number: front surface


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
