"""US8724239B2/embodiment-5: wide-angle lens, 3 elements, 0.96 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.96 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.5267, 0.492, (1.65, 21.4)),  # 1
    (6.4947, 0.436, None),
    (0.0, 0.055, None),  # 3: stop
    (1.15091, 0.809, (1.535, 56.3)),
    (-0.38786, 0.05, None),  # 5
    (-30.851, 0.266, (1.65, 21.4)),
    (0.68051, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.71569e-01, -1.10666e+00, 8.49603e-01, 6.2597e-01, -1.52167e+00, 8.42381e-01, 0.0),
    2: (0.0, 1.84386e+00, -1.38509e+00, -2.63079e+00, 2.27614e+01, 2.74281e+01, 0.0, 0.0),
    4: (2.28298, -8.52777e-01, 1.09634e+01, -1.44811e+02, 8.99244e+02, -2.23273e+03, 0.0, 0.0),
    5: (-1.1734, 5.69435e-01, -3.57295e+00, 2.61633e+00, 2.90353e+01, -2.06191e+01, -1.46143e+02, 0.0),
    6: (-1.0, -2.84454e+00, 4.50268e+00, -2.85015e+01, 3.25047e+01, -7.55341e+01, 1.68196e+02, 4.21084e+02),
    7: (-2.03021, -3.27004e+00, 1.17121e+01, -3.33613e+01, 5.49134e+01, -4.41293e+01, 4.29278e+00, 1.15323e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
