"""US8922914B2/embodiment-7: miniature camera lens, 4 elements, 2.11 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.11 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.107, None),  # 1: stop
    (1.268, 0.453, (1.544, 55.9)),
    (0.0, 0.21, None),
    (-2.812, 0.266, (1.642, 22.8)),
    (3.806, 0.092, None),  # 5
    (-6.325, 0.678, (1.535, 55.7)),
    (-0.534, 0.05, None),
    (1.649, 0.3, (1.535, 55.7)),
    (0.496, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.303, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22941, -2.4239e-02, -7.7457e-02, 1.68e-02, -5.1007e+00, 2.2987e+01, -4.5849e+01, 0.0),
    3: (-1.0, -2.797e-01, 9.9309e-02, -6.9296e+00, 2.7098e+01, -6.3329e+01, 5.604e+01, 0.0),
    4: (-0.62569, -8.8109e-01, -5.9992e-01, 7.8768e-01, -1.1347e+01, 2.9545e+01, 0.0, 0.0),
    5: (1.631, -2.4916e-01, -5.6583e-01, 8.18e-01, -1.5953e+00, 1.5946e+00, 0.0, 0.0),
    6: (69.803, 4.5368e-01, -1.6824e+00, 3.9921e+00, -1.1285e+01, 2.0321e+01, -2.3196e+01, 1.1152e+01),
    7: (-3.7055, -6.0635e-01, 9.188e-01, -1.2318e+00, 1.0464e+00, 4.0605e-01, -2.5228e+00, 1.887e+00),
    8: (-0.9966, -6.6303e-01, 2.6643e-01, 1.1387e+00, -3.3199e+00, 4.0554e+00, -2.5446e+00, 6.6342e-01),
    9: (-4.4991, -4.0808e-01, 5.7483e-01, -7.6037e-01, 6.9676e-01, -4.19e-01, 1.4013e-01, -1.8869e-02),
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
