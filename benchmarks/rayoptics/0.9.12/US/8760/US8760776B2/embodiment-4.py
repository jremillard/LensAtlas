"""US8760776B2/embodiment-4: miniature camera lens, 4 elements, 1.83 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (0.67556, 0.327, (1.544, 55.9)),
    (2.39215, 0.098, None),
    (-40.0, 0.2, (1.634, 23.8)),
    (2.42454, 0.157, None),  # 5
    (-2.06785, 0.394, (1.544, 55.9)),
    (-0.436344, 0.03, None),
    (100.0, 0.241, (1.544, 55.9)),
    (0.50164, 0.3, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.195359, 1.74463e-01, -3.661e-01, 9.21362e+00, -3.49369e+01, 0.0, 0.0, 0.0),
    3: (1.0, -3.41721e-01, -5.34234e+00, 3.33862e+01, -1.90221e+02, 0.0, 0.0, 0.0),
    4: (1.0, -1.39292e+00, -4.02621e+00, -8.11548e+00, 1.85191e+02, -8.50386e+02, 0.0, 0.0),
    5: (26.2318, -5.36433e-01, -3.11531e+00, 9.04273e+00, 0.0, 0.0, 0.0, 0.0),
    6: (17.8303, 8.8075e-01, -1.94771e+00, 3.19953e+01, -3.52837e+02, 1.70484e+03, -4.09604e+03, 3.03122e+03),
    7: (-4.42633, -3.06712e-01, 2.01491e+00, 1.10894e+01, -3.08732e+01, -6.76515e+01, 2.62655e+02, -2.13684e+02),
    8: (-90.0, -7.00131e-01, 1.43114e+00, 2.13089e+00, -9.74126e+00, 1.27912e+01, -7.60949e+00, 1.7426e+00),
    9: (-8.48348, -8.63003e-01, 1.82291e+00, -2.97113e+00, 2.87938e+00, -1.33135e+00, 2.06728e-01, 6.53368e-03),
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
