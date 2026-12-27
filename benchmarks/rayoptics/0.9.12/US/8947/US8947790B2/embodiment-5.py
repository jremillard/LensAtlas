"""US8947790B2/embodiment-5: miniature camera lens, 5 elements, 3.6 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.6 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.324, None),  # 1: stop
    (1.446, 0.467, (1.544, 55.9)),
    (2.557, 0.056, None),
    (1.974, 0.237, (1.632, 23.4)),
    (2.073, 0.517, None),  # 5
    (-4.918, 0.39, (1.544, 55.9)),
    (-3.593, 0.45, None),
    (16.03, 0.342, (1.614, 25.6)),
    (22.835, 0.191, None),
    (1.818, 0.775, (1.544, 55.9)),  # 10
    (1.269, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.034857, -9.2006e-03, 9.896e-02, -2.303e-01, 3.2098e-01, -1.9821e-01, 5.0767e-02, -4.7575e-03),
    3: (-30.0, -9.8419e-02, -1.0748e-01, 7.7178e-01, -1.3847e+00, 1.2548e+00, -4.6709e-01, -5.2672e-02),
    4: (-8.1362, -2.4576e-01, 2.906e-02, 6.9202e-01, -1.1664e+00, 9.5959e-01, -4.0357e-01, -1.9694e-02),
    5: (-2.4616, -6.0867e-02, -9.621e-03, 3.0979e-01, -7.0834e-02, -2.6643e-01, 2.279e-01, -5.184e-10),
    6: (4.3945, -1.1634e-01, -1.6454e-01, -2.2245e-01, 2.1155e+00, -5.0342e+00, 5.2589e+00, -1.931e+00),
    7: (0.72586, -1.002e-01, -8.7187e-02, -5.4538e-01, 1.9145e+00, -2.6651e+00, 1.7422e+00, -4.1555e-01),
    8: (4.2862, 2.7834e-01, -5.5744e-01, 5.4027e-01, -3.8024e-01, 1.5761e-01, -3.2009e-02, 2.1949e-03),
    9: (5.0, 1.4014e-01, -1.8074e-01, 9.1521e-02, -3.805e-02, 1.2254e-02, -2.1605e-03, 1.4392e-04),
    10: (-2.4143, -3.3964e-01, 2.0226e-01, -7.194e-02, 1.6715e-02, -2.432e-03, 1.9959e-04, -7.0364e-06),
    11: (-4.0728, -1.493e-01, 8.632e-02, -3.8714e-02, 1.1317e-02, -1.9606e-03, 1.7964e-04, -6.652e-06),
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
