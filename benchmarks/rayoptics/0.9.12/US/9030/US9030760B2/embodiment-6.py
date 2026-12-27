"""US9030760B2/embodiment-6: miniature camera lens, 4 elements, 1.66 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.66 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (0.89, 0.259, (1.544, 55.9)),
    (2.18, 0.121, None),
    (3.723, 0.19, (1.608, 25.7)),
    (1.103, 0.088, None),  # 5
    (4.546, 0.677, (1.525, 56.4)),
    (-0.256, 0.028, None),
    (-1.935, 0.19, (1.558, 46.2)),
    (0.325, 0.4, None),
    (0.0, 0.1, (1.491, 52.6)),  # 10
    (0.0, 0.351, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.4413, -1.5476e-01, -1.2559e+00, 1.1844e+00, 6.6826e+01, -8.9688e+02, 2.1219e+03, 0.0),
    3: (9.6889, -9.0463e-01, -1.1995e+01, 1.8869e+02, -1.9564e+03, 8.3787e+03, -1.4511e+04, 0.0),
    4: (20.844, -3.3242e+00, -1.0345e+00, -8.8534e+01, 4.2888e+02, -9.5912e+02, 0.0, 0.0),
    5: (-2.4452, -1.9652e+00, 6.9131e+00, -5.1365e+01, 1.5861e+02, -1.5686e+02, 0.0, 0.0),
    6: (15.543, -5.5627e-01, 1.7635e+01, -1.5371e+02, 8.0721e+02, -2.6626e+03, 4.9537e+03, -3.9674e+03),
    7: (-3.9581, -3.1022e+00, 3.2599e+01, -2.1799e+02, 8.77e+02, -1.8841e+03, 2.0125e+03, -8.459e+02),
    8: (-55.763, 1.1786e+00, -1.0547e+01, 3.8772e+01, -8.0404e+01, 9.9742e+01, -6.7603e+01, 1.855e+01),
    9: (-7.4647, -2.6943e-01, -3.4466e-01, 1.4164e+00, -1.6777e+00, 2.9913e-01, 8.8774e-01, -4.9824e-01),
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
