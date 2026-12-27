"""US9316809B2/embodiment-2: miniature camera lens, 4 elements, 1.97 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.97 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.159, None),  # 1: stop
    (0.75, 0.408, (1.544, 55.9)),
    (2.164, 0.154, None),
    (-2.6, 0.2, (1.64, 23.3)),
    (-2.667, 0.279, None),  # 5
    (-2.408, 0.2, (1.64, 23.3)),
    (200.0, 0.03, None),
    (0.639, 0.323, (1.544, 55.9)),
    (0.656, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.209, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1622, 2.0541e-01, 3.1207e+00, -3.4148e+01, 2.039e+02, -5.9566e+02, 6.3289e+02, 0.0),
    3: (-88.051, 1.0446e+00, -1.5564e+01, 1.5229e+02, -1.1414e+03, 4.3618e+03, -6.6974e+03, 0.0),
    4: (-11.617, -5.5791e-01, -1.2268e+01, 1.5471e+02, -1.3273e+03, 5.9144e+03, -9.8182e+03, 0.0),
    5: (-19.029, -1.3183e-01, -8.6625e+00, 7.9273e+01, -4.0129e+02, 1.1802e+03, -1.0321e+03, 0.0),
    6: (-90.0, 2.1253e+00, -2.3195e+01, 1.6601e+02, -9.1074e+02, 3.0332e+03, -5.5511e+03, 4.1972e+03),
    7: (-90.0, -6.9346e-01, 9.0311e+00, -5.1989e+01, 1.4798e+02, -2.4303e+02, 2.1845e+02, -8.2127e+01),
    8: (-8.8269, -2.0133e+00, 4.7408e+00, -8.2378e+00, 1.1518e+01, -1.0634e+01, 5.4211e+00, -1.1478e+00),
    9: (-2.1659, -2.1956e+00, 5.6967e+00, -1.1128e+01, 1.4163e+01, -1.0754e+01, 4.3785e+00, -7.3142e-01),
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
