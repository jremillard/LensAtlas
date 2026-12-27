"""US12717117B2/embodiment-10: miniature camera lens, 6 elements, 2.37 mm, f/2.41. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.37 / 2.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.113, None),  # 1: stop
    (-1.0472, 0.673, (1.545, 56.1)),
    (-1.2221, 0.073, None),
    (-2.0904, 0.8, (1.544, 56)),
    (-1.2765, 0.09, None),  # 5
    (0.0, 0.01, None),
    (0.0, 2.94, (1.835, 42.7)),
    (0.0, 0.01, None),
    (0.0, 0.279, None),
    (-3.2483, 0.22, (1.686, 18.4)),  # 10
    (4.4694, 0.099, None),
    (5.4759, 1.044, (1.544, 56)),
    (-3.2501, 0.1, None),
    (-16.7187, 0.847, (1.544, 56)),
    (-1.2008, 0.03, None),  # 15
    (2.2947, 0.597, (1.534, 55.9)),
    (1.14, 0.592, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.087, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-3.40617, -1.402838e-01, 2.5641056e+00, -1.915939e+01, 7.5382612e+01, -1.4550756e+02, 1.0550909e+02, 0.0, 0.0),
    3: (-8.97412, 5.1510054e-01, -5.5796486e-01, 5.4370894e-01, -1.2053294e+00, 1.1068161e+00, -3.7491723e-01, 0.0, 0.0),
    4: (-69.3632, 1.7492311e-01, -7.6061001e-02, 2.1841895e-01, -4.3569172e+00, 1.0599514e+01, -9.1178826e+00, 0.0, 0.0),
    5: (0.21818, 4.5328209e-02, -1.4702397e-01, 5.7304092e-01, -1.1474699e+00, 1.1415094e+00, -4.9977905e-01, 0.0, 0.0),
    10: (-14.8348, -4.2882223e-02, 1.89353e-02, 2.0207189e-01, -3.1144535e-01, 2.2980556e-01, -9.9563389e-02, 2.4585514e-02, -2.6780496e-03),
    11: (-1.60163, -1.9936306e-02, -5.6930878e-02, 1.2856931e-01, -6.6761576e-02, 2.441846e-03, 6.6455393e-03, -1.3637565e-03, 0.0),
    12: (-4.72293, 4.012287e-02, -8.1622041e-02, 1.010088e-01, -5.6924297e-02, 1.6143591e-02, -2.1244427e-03, 8.8163231e-05, 0.0),
    13: (-1.20765, 2.4621764e-02, 9.7443875e-03, -1.0490761e-03, -9.2135965e-03, 4.8268465e-03, -6.6442727e-04, 0.0, 0.0),
    14: (-90.0, 7.9769202e-02, 4.9274195e-02, -1.383586e-01, 1.1714588e-01, -5.3127334e-02, 1.3597877e-02, -1.8555862e-03, 1.0527554e-04),
    15: (-2.89251, 6.4735111e-03, 1.0524632e-01, -1.3069146e-01, 8.1499735e-02, -2.4728699e-02, 3.2365981e-03, -6.9557355e-05, -1.2918826e-05),
    16: (-0.480077, -2.683436e-01, 5.9272735e-02, 4.8194056e-02, -3.6143959e-02, 1.0623172e-02, -1.5262554e-03, 8.7373344e-05, 0.0),
    17: (-5.74303, -3.3646448e-01, 1.5879557e-01, -1.2937976e-02, -2.15184e-02, 1.1370039e-02, -2.7198137e-03, 3.3556734e-04, -1.7175834e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 10, 4: 12, 5: 14, 6: 16}  # number: front surface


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
