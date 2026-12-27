"""US10310230B2/embodiment-8: camera lens, 5 elements, 11.21 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.21 / 2.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.33, None),  # 1: stop
    (3.811, 1.8, (1.545, 56.1)),
    (-7.011, 0.115, None),
    (-3.696, 0.44, (1.614, 26)),
    (10.334, 0.506, None),  # 5
    (3.626, 1.077, (1.614, 26)),
    (3.735, 0.075, None),
    (3.801, 1.784, (1.661, 20.3)),
    (5.132, 0.726, None),
    (9.369, 0.524, (1.566, 37.4)),  # 10
    (5.856, 0.05, None),
    (0.0, 1.21, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.747, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.65123, -2.3531e-03, 3.4345e-04, -3.2267e-04, 3.5902e-05, -4.9922e-06, 0.0, 0.0),
    3: (-1.1905, 5.8572e-03, 8.4286e-03, -1.3639e-02, 6.598e-03, -1.4603e-03, 1.2471e-04, 0.0),
    4: (-1.1719, 3.5891e-02, -1.1461e-02, 9.8496e-04, 5.1384e-04, 1.9743e-04, -1.6798e-04, 2.4452e-05),
    5: (-77.073, -6.8504e-03, -1.053e-02, 1.719e-02, -9.7951e-03, 3.8482e-03, -9.2099e-04, 9.1179e-05),
    6: (-6.7722, -3.8689e-02, 4.3503e-03, 7.077e-03, -1.8561e-03, 6.0843e-05, 1.494e-05, 0.0),
    7: (1.1985, -8.2139e-02, 9.6271e-02, -6.5228e-02, 2.4708e-02, -4.5176e-03, 3.0406e-04, 0.0),
    8: (1.2886, -4.5232e-02, 8.3593e-02, -6.3418e-02, 2.408e-02, -4.6173e-03, 3.5019e-04, 0.0),
    9: (6.4088, -2.2628e-03, 2.2528e-02, -1.415e-02, 3.7677e-03, -5.4794e-04, 4.4442e-05, 0.0),
    10: (12.888, -8.3814e-02, 3.1371e-02, -9.5718e-03, 1.2679e-03, -3.2862e-05, 0.0, 0.0),
    11: (-5.9649, -7.2257e-02, 2.5316e-02, -8.6335e-03, 1.6887e-03, -1.6135e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
