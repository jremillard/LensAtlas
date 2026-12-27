"""US9995908B2/embodiment-10: miniature camera lens, 4 elements, 3.3 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.3 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.186, None),  # 1: stop
    (1.597, 0.663, (1.544, 55.9)),
    (13.133, 0.428, None),
    (-1.862, 0.31, (1.671, 19.5)),
    (-5.147, 0.225, None),  # 5
    (2.017, 0.482, (1.518, 63.5)),
    (-78.183, 0.498, None),
    (1.643, 0.476, (1.534, 55.9)),
    (0.994, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.325, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4132, -2.5694e-02, 3.9873e-01, -1.6054e+00, 3.0865e+00, -3.0459e+00, 1.1559e+00, 0.0),
    3: (73.692, -1.3242e-01, 2.5113e-01, -1.2471e+00, 2.2169e+00, -1.8449e+00, 5.6725e-01, 0.0),
    4: (-24.285, -7.9968e-01, 1.5667e+00, -3.1121e+00, 5.3131e+00, -4.5053e+00, 1.4006e+00, 0.0),
    5: (-64.822, -4.808e-01, 3.3943e-01, 6.1573e-01, -1.4923e+00, 1.6325e+00, -6.4806e-01, 0.0),
    6: (-7.1048, -8.7255e-02, -2.5778e-01, 5.9227e-01, -5.8806e-01, 3.1527e-01, -8.9618e-02, 1.0626e-02),
    7: (90.0, 5.9281e-02, -3.6165e-01, 4.6065e-01, -2.931e-01, 1.0512e-01, -2.04e-02, 1.647e-03),
    8: (-2.583, -3.5911e-01, 2.3327e-02, 1.0746e-01, -5.6385e-02, 1.2918e-02, -1.4529e-03, 6.5258e-05),
    9: (-3.2962, -2.1478e-01, 9.1367e-02, -2.3265e-02, 2.7006e-03, 1.3831e-04, -6.2175e-05, 3.9562e-06),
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
