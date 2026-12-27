"""US9329361B1/embodiment-5: miniature camera lens, 4 elements, 1.96 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.96 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.041, None),  # 1: stop
    (1.687, 0.443, (1.544, 55.9)),
    (-2.835, 0.242, None),
    (-1.361, 0.225, (1.641, 22.6)),
    (-5.501, 0.093, None),  # 5
    (-2.32, 0.516, (1.544, 55.9)),
    (-0.624, 0.03, None),
    (1.187, 0.369, (1.535, 55.7)),
    (0.514, 0.313, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.49, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (9.0927, -4.254e-01, -1.4805e+00, 1.3207e+01, -1.5499e+02, 6.8126e+02, -1.2385e+03),
    3: (8.6876, -5.1798e-01, 7.6398e-02, -1.2839e+00, 6.3185e-01, 4.8393e+00, -9.9423e+00),
    4: (2.6325, -9.4563e-01, 2.3547e+00, -3.3513e-01, 5.4777e+00, -1.6814e+01, 1.8969e+01),
    5: (-2.6193, -3.9125e-01, 7.4798e-01, -6.9831e-02, 6.6406e-02, -1.0032e+00, 1.141e+00),
    6: (6.0082, 7.9217e-01, -1.7182e+00, 1.631e+00, 1.0176e+00, -3.1213e+00, 2.4333e+00),
    7: (-4.0458, -3.5538e-01, 8.5775e-01, -1.1447e+00, 2.1408e-01, 1.2252e+00, -5.7671e-01),
    8: (-0.57212, -7.0994e-01, 3.4867e-01, 3.3745e-02, -4.6576e-01, 5.3921e-01, -2.1226e-01),
    9: (-4.2103, -2.5643e-01, 1.6656e-01, -9.3994e-02, 2.9158e-02, -2.1889e-03, -9.437e-04),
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
