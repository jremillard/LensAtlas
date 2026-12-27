"""US9488802B2/embodiment-4: wide-angle lens, 6 elements, 2.82 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.82 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.066, None),  # 1: stop
    (1.919, 0.309, (1.544, 55.9)),
    (1.925, 0.09, None),
    (1.216, 0.24, (1.544, 55.9)),
    (1.362, 0.145, None),  # 5
    (2.366, 0.565, (1.544, 55.9)),
    (-3.191, 0.276, None),
    (-0.493, 0.24, (1.64, 23.3)),
    (-0.873, 0.05, None),
    (2.573, 0.692, (1.544, 55.9)),  # 10
    (-0.837, 0.064, None),
    (-12.466, 0.4, (1.544, 55.9)),
    (0.857, 0.35, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.568, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1304, -4.6085e-02, 1.877e-01, -4.9042e-01, -8.1943e-01, 4.3223e+00, -6.203e+00),
    3: (-10.0, -2.7025e-01, 5.5202e-01, -1.0988e+00, -8.0919e-01, 6.6949e-01, -3.4243e-01),
    4: (-5.9733, -2.3433e-01, 5.4339e-01, -1.5028e+00, 3.9319e-01, 2.6664e+00, -7.5558e+00),
    5: (-6.3151, -1.5238e-01, 2.3689e-01, -4.8038e-01, 2.0965e-01, -4.7043e-01, 1.2032e-01),
    6: (-2.0594, -1.5161e-01, -3.3209e-02, 2.6532e-02, -2.1772e-01, 6.4874e-02, 1.9868e-02),
    7: (-9.9189, 1.0883e-02, -1.7866e-01, 1.4862e-03, -1.0334e-02, 1.025e-02, 1.7371e-02),
    8: (-2.0028, 4.3067e-01, -8.3071e-01, 1.1445e+00, -9.4459e-01, 5.7702e-01, -2.0758e-01),
    9: (-3.5513, 1.6688e-01, -2.4687e-01, 3.4134e-01, -2.4418e-01, 1.1654e-01, -2.8446e-02),
    10: (-24.274, -1.6373e-01, 1.7289e-01, -9.1197e-02, 1.649e-02, 1.8546e-04, -5.3761e-04),
    11: (-5.0525, -4.2794e-02, 1.1889e-02, 1.0587e-01, -8.6392e-02, 2.5506e-02, -2.726e-03),
    12: (-41.613, -6.4527e-02, 3.5162e-02, -6.737e-03, 1.9348e-04, 1.004e-04, -9.3161e-06),
    13: (-7.8941, -7.8014e-02, 2.7325e-02, -6.8681e-03, 1.0402e-03, -1.2537e-04, 9.5624e-06),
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
