"""US9207435B2/embodiment-7: miniature camera lens, 5 elements, 3.67 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.67 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (1.39, 0.504, (1.544, 55.9)),
    (16.807, 0.119, None),
    (-7.641, 0.211, (1.632, 23.4)),
    (5.208, 0.298, None),  # 5
    (3.494, 0.298, (1.607, 26.6)),
    (6.654, 0.595, None),
    (-5.828, 0.341, (1.632, 23.4)),
    (15.523, 0.05, None),
    (1.509, 0.995, (1.544, 55.9)),  # 10
    (1.515, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.011628, -2.8889e-02, 1.1835e-01, -3.8046e-01, 4.8521e-01, -3.8541e-01, 7.8857e-02, 0.0),
    3: (-1.0, -3.0238e-02, -2.9631e-01, 1.1598e+00, -2.2118e+00, 1.9851e+00, -6.8082e-01, 0.0),
    4: (-13.246, -4.949e-02, 8.3107e-02, 7.0936e-01, -1.8373e+00, 2.0226e+00, -7.6155e-01, 0.0),
    5: (-30.0, -2.3407e-02, 2.4462e-01, -1.2686e-02, 4.888e-02, -4.1231e-01, 4.9115e-01, 0.0),
    6: (-0.55124, -1.9597e-01, -1.9694e-01, -8.8463e-02, 3.119e+00, -9.0502e+00, 1.03e+01, -4.1666e+00),
    7: (5.0, -1.2376e-01, -1.4439e-02, -8.5592e-01, 2.988e+00, -4.5461e+00, 3.3046e+00, -9.0365e-01),
    8: (-29.568, 4.0402e-01, -7.6778e-01, 7.9119e-01, -5.9476e-01, 2.6342e-01, -6.1983e-02, 6.683e-03),
    9: (-1.0, 1.3164e-01, -1.8651e-01, 1.1563e-01, -5.8206e-02, 2.094e-02, -4.1852e-03, 3.3242e-04),
    10: (-1.3349, -3.9047e-01, 2.5319e-01, -1.0116e-01, 2.6094e-02, -4.1728e-03, 3.7669e-04, -1.4734e-05),
    11: (-2.4765, -1.8196e-01, 1.0912e-01, -5.4256e-02, 1.763e-02, -3.3647e-03, 3.4089e-04, -1.4052e-05),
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
