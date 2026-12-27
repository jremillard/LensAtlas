"""US8879168B1/embodiment-7: miniature camera lens, 4 elements, 1.21 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.21 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.002, None),  # 1: stop
    (1.964, 0.379, (1.542, 62.9)),
    (-0.764, 0.071, None),
    (-1.605, 0.18, (1.633, 23.4)),
    (-20.135, 0.098, None),  # 5
    (-0.6, 0.4, (1.514, 56.8)),
    (-0.372, 0.05, None),
    (0.786, 0.24, (1.633, 23.4)),
    (0.392, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.034, -7.2843e-01, -2.9183e+00, -4.9097e+00, -4.0115e+02, 0.0, 0.0, 0.0),
    3: (-22.871, -7.4869e+00, 4.8449e+01, -2.5211e+02, 4.6588e+02, 0.0, 0.0, 0.0),
    4: (-27.875, -4.1759e+00, -1.3019e+01, 3.1822e+02, -2.5505e+03, 7.2078e+03, 6.265e-07, 0.0),
    5: (-49.19, -1.9226e+00, 9.6663e+00, -5.4791e+01, 1.0263e+02, 0.0, 0.0, 0.0),
    6: (-2.008, -1.3068e+00, 2.8009e+01, -1.6558e+02, 6.2555e+02, -1.3654e+03, 1.5131e+03, -6.577e+02),
    7: (-1.4562, -8.2708e-01, 1.0785e+01, -8.0473e+01, 3.5698e+02, -6.2098e+02, 3.5265e+02, 0.0),
    8: (-18.86, 6.9571e-01, -1.2704e+01, 6.0118e+01, -1.54e+02, 2.0335e+02, -1.2947e+02, 3.1304e+01),
    9: (-3.5665, -1.3961e+00, 3.3601e+00, -5.0612e+00, 3.351e+00, -4.1787e-01, -3.7943e-01, 9.0462e-02),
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
