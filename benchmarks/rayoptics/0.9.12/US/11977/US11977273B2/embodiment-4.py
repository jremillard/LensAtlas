"""US11977273B2/embodiment-4: miniature camera lens, 3 elements, 1.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.2 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.038, None),  # 1: stop
    (0.721, 0.285, (1.544, 56)),
    (-2.109, 0.165, None),
    (-0.331, 0.187, (1.544, 56)),
    (-0.329, 0.079, None),  # 5
    (1.401, 0.195, (1.544, 56)),
    (0.598, 0.084, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.13, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.3681, 5.203e-02, 3.4565e+01, -5.8406e+02, -1.1821e+03, 2.491e+04, 5.5585e+05, -5.228e+06),
    3: (24.58, -1.8664e+00, -1.8272e+01, 9.3994e+01, 6.6402e+02, -1.9859e+03, -4.869e+04, 8.3694e+04),
    4: (-0.97884, -5.9509e-01, 2.0953e+01, 5.87e+02, -3.6009e+03, -6.957e+03, 2.2021e+04, 1.4661e+05),
    5: (-3.6797, -4.7926e+00, 5.105e+01, 9.7087e+01, 3.5696e+01, -5.4133e+03, -1.148e+04, 9.1373e+04),
    6: (2.7071, -2.6972e+00, 8.7477e+00, -2.2301e+01, -2.3357e+01, 3.0097e+02, -6.962e+02, 5.5261e+02),
    7: (-10.466, -1.4048e+00, 2.9759e+00, -4.4865e+00, -2.917e+00, 7.163e+00, 1.2846e+01, -2.6628e+01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
# From surface 7, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[6:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
