"""US8879173B2/example-4: miniature camera lens, 4 elements, 3.88 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.88 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.465, 0.34, (1.6142, 26)),  # 1
    (1.448, 0.15, None),
    (0.0, 0.0, None),  # 3: stop
    (1.135, 0.5, (1.5247, 56.2)),
    (40.467, 1.125, None),  # 5
    (-0.569, 0.35, (1.6142, 26)),
    (-1.093, 0.02, None),
    (1.005, 0.86, (1.5247, 56.2)),
    (2.14, 0.28, None),
    (0.0, 0.3, (1.5163, 64.1)),  # 10
    (0.0, 1.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.9922, -1.742e-01, 2.709e-02, 5.347e-02, -1.171e-01, -5.845e-03, 1.993e-01, -1.377e-01),
    2: (-7.709, -7.554e-02, -1.682e-01, 1.2e-01, 2.797e-01, -8.835e-03, -8.252e-01, 4.638e-01),
    4: (-3.15, 1.163e-01, -2.665e-02, 3.458e-02, 8.884e-02, -8.052e-02, -1.414e-01, 2.69e-01),
    5: (-3177.0, 7.084e-02, 5.404e-02, -2.26e-02, -1.236e-01, 3.306e-02, 7.744e-03, 2.109e-01),
    6: (-3.005, -2.372e-01, -2.654e-01, 1.618e-02, 8.959e-02, -2.184e-02, -1.415e-01, -4.499e-02),
    7: (-3.065, -1.049e-01, -2.78e-02, -5.889e-03, 9.94e-03, 1.075e-02, 4.766e-03, -2.564e-03),
    8: (-7.241, -5.166e-03, -1.886e-03, 3.678e-04, 8.219e-05, -3.132e-06, -4.627e-06, 3.669e-07),
    9: (-10.99, -1.009e-02, -9.874e-04, 5.96e-05, 1.283e-05, 2.616e-06, 6.416e-07, -2.415e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
