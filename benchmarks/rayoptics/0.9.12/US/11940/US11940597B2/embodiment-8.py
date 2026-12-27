"""US11940597B2/embodiment-8: telephoto lens, 4 elements, 12.3 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 12.3 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.625, None),  # 1
    (2.617, 2.5, (1.544, 55.9)),
    (-10.524, 0.03, None),
    (23.415, 0.827, (1.839, 23.9)),
    (1.823, 0.33, None),  # 5
    (0.0, 0.2, None),  # 6: stop
    (6.062, 1.013, (1.704, 14)),
    (20.072, 0.109, None),
    (17.2, 1.1, (1.584, 28.2)),
    (-100.0, 0.5, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.508, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.037079, -3.0083e-04, 1.8716e-06, -2.0284e-05, -2.155e-05, 1.2416e-05, -2.2556e-06, 0.0),
    3: (0.0, 3.6269e-02, -8.9619e-02, 1.4222e-01, -1.1977e-01, 5.6369e-02, -1.5231e-02, 1.9304e-03),
    4: (0.0, 2.0681e-03, -5.8054e-02, 9.2919e-02, -6.0577e-02, 1.312e-02, 1.7719e-03, -8.2882e-04),
    5: (-1.1687, 8.915e-03, -5.8307e-03, 2.1259e-02, 1.9508e-02, 6.3503e-03, -6.1589e-02, 3.5625e-02),
    7: (0.0, 3.445e-02, -1.4202e-02, 1.339e-03, 3.919e-02, -3.428e-02, 2.2093e-03, 4.0198e-03),
    8: (0.0, 4.6515e-02, -3.1379e-02, 1.029e-02, 6.456e-02, -3.6504e-02, -1.7447e-02, 1.0948e-02),
    9: (0.0, 1.0745e-02, -2.0807e-02, -9.21e-03, 9.8966e-02, -8.1078e-02, 1.601e-02, 1.4588e-03),
    10: (0.0, -2.0278e-02, 1.2707e-03, -3.9188e-04, 1.0269e-03, 1.9862e-04, -5.993e-04, 1.6612e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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
