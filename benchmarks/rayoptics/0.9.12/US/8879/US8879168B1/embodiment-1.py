"""US8879168B1/embodiment-1: miniature camera lens, 4 elements, 1.6 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.6 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (1.836, 0.354, (1.544, 55.9)),
    (-3.809, 0.167, None),
    (-14.578, 0.255, (1.634, 23.8)),
    (6.967, 0.087, None),  # 5
    (-1.176, 0.573, (1.544, 55.9)),
    (-0.473, 0.05, None),
    (1.344, 0.369, (1.634, 23.8)),
    (0.5, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.3274, -9.4059e-02, -1.8379e+00, 5.2451e+00, -3.1032e+01, 0.0, 0.0, 0.0),
    3: (-1.0, -1.1439e+00, -8.3102e-01, 1.763e-01, 1.1498e+00, 0.0, 0.0, 0.0),
    4: (10.0, -1.9074e+00, 8.3705e-01, -3.8869e+01, 2.245e+02, -3.2168e+02, 0.0, 0.0),
    5: (-90.0, -7.122e-01, 1.3308e+00, -9.1289e-01, -1.5698e+00, 0.0, 0.0, 0.0),
    6: (-5.3421, -2.6272e-01, 4.8404e+00, -7.6619e+00, -2.1763e+01, 8.8738e+01, -1.1142e+02, 4.6554e+01),
    7: (-1.9395, -3.7834e-01, 1.3641e+00, -5.2469e+00, 1.2705e+01, -1.1792e+01, 3.6291e+00, 0.0),
    8: (-39.488, 3.0136e-01, -1.2162e+00, 1.4877e+00, -8.6813e-01, 6.5819e-02, 1.1454e-01, -2.8314e-02),
    9: (-5.3443, -8.2354e-02, -1.13e-01, 1.8295e-01, -1.3073e-01, 4.9965e-02, -1.1058e-02, 1.1206e-03),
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
