"""US10948690B2/embodiment-4: miniature camera lens, 5 elements, 6.51 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.51 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.565, None),  # 1: stop
    (1.692, 0.997, (1.545, 56.1)),
    (-2.409, 0.045, None),
    (-2.158, 0.449, (1.671, 19.3)),
    (-2.935, 0.054, None),  # 5
    (-6.027, 0.23, (1.544, 56)),
    (2.278, 0.231, None),
    (0.0, 0.128, None),
    (7.272, 0.23, (1.544, 56)),
    (3.582, 1.942, None),  # 10
    (-3.907, 0.625, (1.544, 56)),
    (-65.561, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.269, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.25397, -3.1098e-03, 8.6588e-03, -1.2733e-02, 7.8794e-03, -2.6483e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-13.782, 1.0042e-01, -7.0384e-02, 1.6577e-02, 2.1957e-02, -1.9393e-02, 4.2901e-03, 0.0, 0.0, 0.0),
    4: (-3.2006, 2.202e-01, -1.8182e-01, 7.9048e-02, 4.3427e-02, -6.9699e-02, 3.1198e-02, -5.1358e-03, 0.0, 0.0),
    5: (2.9085, 3.8245e-01, -4.074e-01, 2.8483e-01, 1.4715e-01, -2.481e-01, 4.4591e-02, 1.5636e-02, 0.0, 0.0),
    6: (2.2071, 3.262e-01, -2.9986e-01, -2.0387e-01, 1.6049e+00, -2.2258e+00, 1.3674e+00, -3.2868e-01, 0.0, 0.0),
    7: (-12.905, -5.3824e-03, 2.2253e-01, -9.0474e-01, 2.1862e+00, -2.5588e+00, 1.4528e+00, -2.4476e-01, 0.0, 0.0),
    9: (42.84, -2.7637e-01, 5.419e-01, -2.1929e+00, 5.3168e+00, -7.314e+00, 5.2038e+00, -1.5176e+00, 0.0, 0.0),
    10: (5.1362, -1.4526e-01, 4.6392e-01, -1.4633e+00, 3.1185e+00, -3.7617e+00, 2.3559e+00, -5.9872e-01, 0.0, 0.0),
    11: (1.6933, -1.1609e-01, 1.19e-01, -9.9606e-02, 6.2505e-02, -2.6497e-02, 7.4312e-03, -1.3118e-03, 1.3108e-04, -5.6252e-06),
    12: (90.0, -1.6282e-01, 8.3104e-02, -3.308e-02, 8.2848e-03, -1.1574e-03, 1.1413e-04, -3.0959e-05, 6.9775e-06, -5.177e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
