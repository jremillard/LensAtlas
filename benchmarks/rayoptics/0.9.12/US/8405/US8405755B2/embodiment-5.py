"""US8405755B2/embodiment-5: miniature camera lens, 4 elements, 3.11 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.11 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (1.52574, 0.462, (1.53, 55.8)),
    (36.28095, 0.556, None),
    (-0.91435, 0.303, (1.65, 21.4)),
    (-1.88853, 0.14, None),  # 5
    (3.77949, 0.764, (1.53, 55.8)),
    (-2.25755, 0.151, None),
    (1.02089, 0.396, (1.53, 55.8)),
    (0.69932, 0.663, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.67821, -7.19156e-03, -1.02054e-01, 8.78492e-01, -4.46307e+00, 5.79062e+00, 5.84685e+00, -1.30278e+01),
    3: (559.744, -1.17689e-01, -6.70654e-03, -4.44025e-01, 4.40093e-01, -1.07213e+00, 3.09655e+00, -3.16889e+00),
    4: (-5.12257, -8.35842e-01, 2.10522e+00, -3.77587e+00, 5.47187e+00, -6.16972e+00, 5.14749e+00, -2.27569e+00),
    5: (0.448878, -1.8791e-01, 8.79599e-01, -1.40392e+00, 1.83734e+00, -1.44541e+00, 6.32747e-01, -1.2837e-01),
    6: (5.34608, -7.12609e-02, 1.33012e-01, -1.49377e-01, 6.28195e-02, 2.46559e-03, -9.83504e-03, 1.99904e-03),
    7: (-0.781823, 4.77009e-02, 4.60609e-02, -4.62243e-02, 9.23869e-03, 2.35078e-03, -6.81741e-04, -4.1246e-05),
    8: (-3.69025, -2.26989e-01, 1.25962e-01, -5.77616e-02, 1.84792e-02, -2.77275e-03, 1.4116e-04, -2.24077e-06),
    9: (-2.78243, -1.61585e-01, 7.72381e-02, -2.4642e-02, 3.0913e-03, 6.55613e-04, -2.45974e-04, 2.46748e-05),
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
