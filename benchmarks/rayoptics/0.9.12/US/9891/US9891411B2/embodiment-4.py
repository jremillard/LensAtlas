"""US9891411B2/embodiment-4: miniature camera lens, 5 elements, 3.608 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.608 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.01, None),  # 1: stop
    (2.203982664, 0.509, (1.515, 56.55)),
    (8.545115132, 0.0, None),
    (0.0, 0.233, None),
    (8.57314225, 0.2, (1.642, 22.46)),  # 5
    (3.009442429, 0.126, None),
    (4.383515797, 0.361, (1.545, 55.96)),
    (-48.04160928, 0.592, None),
    (-2.618667281, 0.585, (1.545, 55.96)),
    (-0.894589412, 0.1, None),  # 10
    (2.895720542, 0.5, (1.545, 55.96)),
    (0.849900761, 0.699, None),
    (0.0, 0.42, None),
    (0.0, 0.675, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-11.49384, 6.903448e-02, 1.430597e-01, -7.421515e-01, 1.485228e+00, -1.690058e+00, 1.024396e+00, -2.652454e-01, 5.170213e-05),
    3: (51.33785, -1.122808e-01, 2.172585e-01, -7.597869e-01, 1.218324e+00, -1.165078e+00, 6.104922e-01, -1.389226e-01, 0.0),
    5: (-90.9981, -1.910695e-01, 2.811059e-01, -7.45379e-01, 1.041116e+00, -7.901661e-01, 3.099708e-01, -4.802267e-02, 0.0),
    6: (-42.65744, -1.360327e-01, 4.753562e-01, -1.121127e+00, 1.447988e+00, -1.044129e+00, 3.886715e-01, -5.866395e-02, 0.0),
    7: (-14.859, -2.347956e-01, 5.749019e-01, -9.132281e-01, 8.817972e-01, -5.312952e-01, 1.909436e-01, -3.059698e-02, 0.0),
    8: (-91.0, -1.613054e-01, 2.668655e-01, -4.701049e-01, 6.118393e-01, -5.232349e-01, 2.499582e-01, -4.726179e-02, 0.0),
    9: (0.157384, -1.361271e-01, 1.69169e-01, -2.164328e-01, 2.301093e-01, -1.466223e-01, 5.338842e-02, -8.541943e-03, 0.0),
    10: (-3.076788, -7.934995e-03, -6.552293e-02, 8.58822e-02, -8.650795e-02, 6.485533e-02, -2.301498e-02, 2.937819e-03, 0.0),
    11: (-90.94598, 4.7069e-02, -5.96974e-02, 2.808755e-02, -8.16448e-03, 1.404226e-03, -1.274012e-04, 4.68812e-06, 0.0),
    12: (-6.370065, -2.437888e-02, 1.952056e-03, 9.449447e-05, -1.082569e-04, 1.551474e-05, -7.406281e-07, -9.228775e-10, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
