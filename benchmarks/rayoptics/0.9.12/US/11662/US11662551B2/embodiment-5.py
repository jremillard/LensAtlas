"""US11662551B2/embodiment-5: miniature camera lens, 4 elements, 1.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.042, None),  # 1: stop
    (3.739, 0.6, (1.545, 56.1)),
    (-2.979, 0.142, None),
    (1.214, 0.392, (1.669, 19.5)),
    (0.827, 0.309, None),  # 5
    (-1.41, 0.676, (1.639, 23.5)),
    (-0.585, 0.03, None),
    (1.35, 0.39, (1.66, 20.4)),
    (0.642, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.133, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-100.0, -3.343e-02, -1.2886e+00, 2.3483e+00, -7.7954e+00, 0.0, 0.0, 0.0),
    3: (17.952, -2.0564e+00, 6.3286e+00, -1.3365e+01, 1.312e+01, 0.0, 0.0, 0.0),
    4: (-33.031, -5.8698e-01, -8.5441e+00, 4.8786e+01, -1.3391e+02, 2.0132e+02, -1.2636e+02, 0.0),
    5: (-1.28963, -1.0592e+00, -1.1965e-01, 5.284e+00, -1.4433e+01, 1.7027e+01, -8.2658e+00, 0.0),
    6: (-0.15742, 5.077e-01, -7.5861e-02, -8.912e-01, 6.2184e+00, -1.6401e+01, 2.0165e+01, -1.0001e+01),
    7: (-3.2961, -3.5068e-01, 2.6282e-01, 7.1284e-01, -3.4333e+00, 6.4016e+00, -5.1806e+00, 1.5925e+00),
    8: (-1.5372, -7.1456e-01, 1.3929e+00, -2.1589e+00, 2.2301e+00, -1.4194e+00, 4.9114e-01, -6.9761e-02),
    9: (-6.2195, -5.3751e-01, 9.9759e-01, -1.4041e+00, 1.2903e+00, -7.2436e-01, 2.1879e-01, -2.6861e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
