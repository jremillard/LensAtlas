"""US9182572B2/embodiment-1: miniature camera lens, 5 elements, 3.53 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.53 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.199, None),  # 1: stop
    (1.549, 0.505, (1.544, 55.9)),
    (3.902, 0.225, None),
    (-2.592, 0.2, (1.639, 23.5)),
    (-13.787, 0.123, None),  # 5
    (1.79, 0.422, (1.544, 55.9)),
    (-31.957, 0.606, None),
    (-0.889, 0.342, (1.639, 23.5)),
    (-1.315, 0.199, None),
    (1.306, 0.75, (1.535, 55.7)),  # 10
    (1.267, 0.726, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.86115, 6.1672e-03, 1.0049e-01, -5.9482e-01, 1.1826e+00, -1.2411e+00, 4.3565e-01, 0.0),
    3: (-1.0, -7.7832e-03, -5.8571e-01, 2.1414e+00, -6.0806e+00, 7.9504e+00, -3.733e+00, 0.0),
    4: (-1.5418, 6.463e-02, -4.4718e-01, 1.6989e+00, -4.3416e+00, 6.5517e+00, -4.0881e+00, 5.9789e-01),
    5: (68.51, -8.7614e-02, -1.3681e-01, 1.407e+00, -3.0745e+00, 3.849e+00, -2.0934e+00, 2.5116e-01),
    6: (-2.9761, -1.1164e-01, -1.5728e-02, 2.1199e-01, -3.3562e-01, 1.3979e-01, 6.98e-02, -4.6189e-02),
    7: (-1.0, 1.08e-01, -2.6748e-01, 3.1495e-01, -2.6471e-01, 1.5528e-01, -4.9192e-02, 6.2746e-03),
    8: (-5.4466, -2.9125e-01, 7.2114e-01, -1.652e+00, 2.4649e+00, -2.0175e+00, 8.5992e-01, -1.5374e-01),
    9: (-0.49166, 7.2238e-02, 7.2433e-02, -2.2627e-01, 3.1937e-01, -1.9262e-01, 5.192e-02, -5.2503e-03),
    10: (-7.6709, -6.8203e-02, -2.6419e-02, 4.2274e-02, -2.483e-02, 7.5737e-03, -1.1451e-03, 6.8272e-05),
    11: (-4.5916, -6.3577e-02, 1.8826e-02, -3.4738e-03, -1.5197e-04, 1.6994e-04, -3.053e-05, 2.1036e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
