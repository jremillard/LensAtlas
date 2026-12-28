"""US8941933B2/embodiment-9: miniature camera lens, 4 elements, 2.71 mm, f/2.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.71 / 2.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.109, None),  # 1: stop
    (1.361, 0.673, (1.542, 62.9)),
    (-14.468, 0.382, None),
    (-2.294, 0.357, (1.65, 21.4)),
    (2.294, 0.03, None),  # 5
    (2.87, 0.604, (1.583, 30.2)),
    (-1.226, 0.162, None),
    (1.612, 0.394, (1.535, 55.7)),
    (0.711, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.052706, -4.7995e-02, 0.0, -1.2201e-01, 0.0, 1.0114e-01, 0.0, -3.6847e-01, 0.0, -5.9614e-01, 0.0, 8.7877e-01, 0.0, 0.0),
    3: (-90.0, -2.3114e-01, 0.0, -8.2158e-02, 0.0, -1.2578e-01, 0.0, -9.9374e-01, 0.0, 3.3524e+00, 0.0, -2.5192e+00, 0.0, -1.139e+00),
    4: (-45.913, -1.0948e+00, 0.0, 2.6055e+00, 0.0, -6.8607e+00, 0.0, 1.3086e+01, 0.0, -9.6817e+00, 0.0, -1.9788e-01, 0.0, 1.0924e+00),
    5: (5.8056, -6.8707e-01, -4.1225e-02, 4.3976e-01, -3.9748e-02, -4.4726e-01, 6.8292e-02, 6.681e-01, 5.2531e-02, -1.8848e-01, -4.1212e-02, -4.5826e-02, -3.5238e-02, 1.6612e-01),
    6: (-58.014, 2.3045e-01, 0.0, -1.7833e+00, 0.0, 4.856e+00, 0.0, -8.9594e+00, 0.0, 9.7597e+00, 0.0, -5.4832e+00, 0.0, 8.7063e-01),
    7: (0.14147, 1.9771e-01, 0.0, 4.3586e-01, 0.0, -4.8286e-01, 0.0, 2.0134e-01, 0.0, -4.4078e-02, 0.0, 1.1437e-02, 0.0, 3.9541e-03),
    8: (-18.403, -4.6877e-01, 0.0, 5.4753e-01, 0.0, -3.3425e-01, 0.0, 1.5791e-01, 0.0, -6.4405e-02, 0.0, 1.7864e-02, 0.0, -2.2196e-03),
    9: (-4.3997, -2.9382e-01, 0.0, 2.8616e-01, 0.0, -1.9158e-01, 0.0, 8.1799e-02, 0.0, -2.2211e-02, 0.0, 3.8461e-03, 0.0, -3.441e-04),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
