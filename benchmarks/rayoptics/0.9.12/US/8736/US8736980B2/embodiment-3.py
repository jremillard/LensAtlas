"""US8736980B2/embodiment-3: wide-angle lens, 5 elements, 1.11 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.11 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.891, 0.538, (1.544, 55.9)),  # 1
    (-2.278, 0.272, None),
    (-1.626, 0.323, (1.544, 55.9)),
    (-1.274, -0.038, None),
    (0.0, 0.068, None),  # 5: stop
    (1.828, 0.842, (1.544, 55.9)),
    (-0.495, 0.084, None),
    (-0.236, 0.23, (1.634, 23.8)),
    (-0.881, 0.03, None),
    (0.384, 0.422, (1.535, 56.3)),  # 10
    (0.911, 0.4, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.153, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-20.0, 1.5399e-01, -5.0252e-02, -1.7731e-02, 4.9081e-02, -2.8043e-02, 5.9558e-03, 0.0),
    2: (-20.0, 6.2635e-01, -1.011e+00, 1.6824e+00, -1.0369e+00, -1.2972e-01, 7.8672e-01, 0.0),
    3: (-19.968, -2.0882e-01, -3.5864e+00, 2.8874e+01, -1.1994e+02, 1.8703e+02, 1.8214e-06, 0.0),
    4: (-9.3476, -8.0758e-01, -3.9612e-01, 8.9836e+00, -4.8878e+01, 1.9727e+02, -1.6096e-08, 0.0),
    6: (1.2367, -5.0412e-01, 4.3618e+00, -9.2994e+01, 7.8314e+02, -3.3211e+03, 5.7411e+03, 0.0),
    7: (-8.6142, -4.8339e+00, 2.0562e+01, -6.76e+01, 1.3588e+02, -1.5482e+02, 8.4439e+01, 0.0),
    8: (-3.4376, -5.1726e+00, 3.9173e+01, -1.6292e+02, 3.6999e+02, -4.1555e+02, 1.6685e+02, 0.0),
    9: (-0.018398, -1.1448e+00, 1.436e+01, -4.5494e+01, 8.0531e+01, -7.6798e+01, 3.0947e+01, 1.5897e-01),
    10: (-5.82, 1.6813e-02, -9.7903e-01, 2.2584e+00, -3.1104e+00, 2.4671e+00, -9.9623e-01, 0.0),
    11: (-0.75331, -4.3084e-01, -5.009e-01, 1.7184e+00, -2.3444e+00, 1.7026e+00, -6.4944e-01, 1.0221e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
