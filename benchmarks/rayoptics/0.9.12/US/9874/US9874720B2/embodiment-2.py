"""US9874720B2/embodiment-2: miniature camera lens, 5 elements, 4.26 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.26 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.355, None),  # 1: stop
    (1.433, 0.598, (1.514, 56.8)),
    (13.186, 0.049, None),
    (14.07, 0.23, (1.645, 22.5)),
    (3.301, 0.418, None),  # 5
    (-29.974, 0.31, (1.645, 22.5)),
    (184.09, 0.455, None),
    (2.592, 0.358, (1.583, 30.2)),
    (2.539, 0.482, None),
    (1.857, 0.813, (1.514, 56.8)),  # 10
    (1.458, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.502, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2975, 1.2862e-01, 3.9649e-02, -2.015e-01, 2.9272e-01, -1.5467e-01, 3.7769e-04, -6.3564e-05),
    3: (81.912, -1.9618e-01, 4.0625e-01, -3.3533e-01, 5.6801e-02, 5.4258e-03, 4.439e-03, -3.9417e-04),
    4: (87.117, -2.5172e-01, 6.9076e-01, -8.0504e-01, 5.8341e-01, -3.8992e-01, 2.539e-01, -6.9494e-02),
    5: (-22.073, -3.2237e-02, 4.4486e-01, -1.2562e+00, 3.3213e+00, -5.6475e+00, 5.1544e+00, -1.8174e+00),
    6: (84.244, -2.2106e-01, 1.7191e-01, -7.4596e-01, 2.2556e+00, -3.8055e+00, 3.3412e+00, -1.1189e+00),
    7: (-90.0, -2.3927e-01, 2.7268e-01, -7.2621e-01, 1.3911e+00, -1.5388e+00, 9.2822e-01, -2.1942e-01),
    8: (-60.541, 7.4805e-02, -1.9078e-01, 1.7742e-01, -1.5111e-01, 8.7045e-02, -2.8469e-02, 3.9818e-03),
    9: (-71.121, -1.502e-02, 2.8248e-02, -6.3923e-02, 4.4907e-02, -1.5386e-02, 2.6362e-03, -1.8365e-04),
    10: (-18.799, -1.1421e-01, 1.184e-02, 1.2119e-02, -4.427e-03, 5.661e-04, -1.9588e-05, -8.2651e-07),
    11: (-7.5324, -5.3886e-02, 1.1688e-02, -3.324e-03, 8.1285e-04, -1.3714e-04, 1.2803e-05, -4.6805e-07),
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
