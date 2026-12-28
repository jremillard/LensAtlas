"""US10386605B2/embodiment-2: zoom lens, 5 elements, 10 to 9.79 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3

POSITIONS = {  # focal length, F-number, object distance, d5
    1: (10.0, 2.8, 1e10, 0.375),
    2: (9.79, 2.8, 400.0, 0.428),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.32369, -2.2324e-03, 1.1254e-04, -1.9369e-04, 4.889e-05, -5.6958e-06, 0.0),
    5: (99.0, 1.9004e-02, -1.4428e-03, 6.0405e-04, -1.9373e-04, 2.991e-04, 0.0),
    6: (-13.081, 7.5068e-02, -6.2372e-02, 2.9471e-02, -6.4473e-03, 5.0905e-04, 0.0),
    7: (-46.138, 2.8469e-01, -3.6842e-01, 3.0495e-01, -1.7173e-01, 5.9366e-02, -8.8332e-03),
    8: (27.888, 7.8784e-02, -2.3684e-01, 2.2073e-01, -1.278e-01, 4.6476e-02, -7.1898e-03),
    9: (30.396, -5.6339e-02, -1.2101e-03, 3.6543e-02, -6.2712e-03, -6.9518e-03, 2.5174e-03),
    10: (-3.585, 2.2869e-02, -3.3768e-03, 5.1575e-02, -5.093e-02, 1.8432e-02, -2.8196e-03),
    11: (-13.708, 3.1945e-02, 4.0545e-02, -6.4039e-02, 3.4189e-02, -8.6884e-03, 8.665e-04),
    12: (-8.1028, -1.086e-01, 6.9059e-02, -8.3131e-02, 4.9523e-02, -1.2168e-02, 1.0877e-03),
    13: (72.976, -8.6809e-02, 3.5208e-02, -2.8802e-02, 1.6372e-02, -4.4883e-03, 4.9911e-04),
}  # fmt: skip


def rows(d5):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 5.0, (1.847, 23.8)),  # 1
        (0.0, 1.426, None),
        (0.0, -0.726, None),  # 3: stop
        (2.608, 2.077, (1.544, 55.9)),
        (-43.274, d5, None),  # 5
        (-2.113, 0.468, (1.66, 20.4)),
        (-5.95, 0.141, None),
        (8.592, 0.679, (1.66, 20.4)),
        (-8.871, 0.329, None),
        (-1.908, 0.529, (1.615, 26)),  # 10
        (-3.935, 0.118, None),
        (11.858, 0.442, (1.544, 55.9)),
        (15.796, 0.2, None),
        (0.0, 0.21, (1.517, 64.2)),
        (0.0, 0.2, None),  # 15
        (0.0, 5.1, (1.517, 64.2)),
        (0.0, 0.667, None),
    ]


ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
for number, front in ELEMENTS.items():
    radius, thickness, _ = table[front]  # the rear surface, with air behind it
    pair = [table[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
