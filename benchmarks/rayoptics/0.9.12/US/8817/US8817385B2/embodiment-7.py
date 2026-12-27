"""US8817385B2/embodiment-7: miniature camera lens, 5 elements, 3.29 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.29 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.223, None),  # 1: stop
    (1.222, 0.561, (1.544, 55.9)),
    (4.203, 0.194, None),
    (4.583, 0.27, (1.64, 23.3)),
    (1.593, 0.171, None),  # 5
    (-9.206, 0.42, (1.544, 55.9)),
    (-0.801, 0.13, None),
    (-0.766, 0.361, (1.64, 23.3)),
    (-0.953, 0.499, None),
    (-1.218, 0.434, (1.544, 55.9)),  # 10
    (29.25, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.20823, -1.5601e-02, 1.6225e-01, -5.3252e-01, 9.0782e-01, -5.1456e-01, -2.5526e-01, 0.0),
    3: (2.2377, -1.2814e-01, 2.4647e-02, -4.765e-02, -6.9337e-01, 5.0095e-01, -5.8443e-01, 0.0),
    4: (-20.0, -6.1915e-01, 3.275e-01, -1.2497e+00, 1.246e+00, 4.5299e-01, -1.2299e+00, 0.0),
    5: (-0.42417, -4.0119e-01, 3.7949e-01, -4.2583e-01, -1.8399e-01, 1.0461e+00, -3.8631e-01, 0.0),
    6: (-1.0, 1.1033e-02, 4.16e-01, -2.8706e-02, -4.2066e-01, -1.2194e+00, 3.4416e+00, -2.1947e+00),
    7: (-0.63745, 6.9696e-01, -1.6015e-01, 1.5275e-01, 2.9951e-01, -3.7929e-01, 1.395e-01, -1.1259e-01),
    8: (-2.1912, 7.7386e-01, -8.2303e-01, 8.4558e-01, -6.5923e-01, 1.4371e-01, 1.8843e-01, -1.2459e-01),
    9: (-1.1168, 3.7818e-01, -2.1561e-01, 1.7102e-01, 4.4316e-02, -8.1419e-02, -4.3827e-02, 3.3316e-02),
    10: (-4.8785, -1.1043e-01, 1.0374e-01, -1.1571e-01, 5.5927e-02, 2.9237e-02, -2.9896e-02, 6.3162e-03),
    11: (-1.0, -5.0683e-02, 2.5786e-02, -2.9297e-02, 1.33e-02, -1.6619e-03, -5.8056e-04, 1.5925e-04),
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
