"""US8817385B2/embodiment-8: miniature camera lens, 5 elements, 3.02 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.02 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.208, None),  # 1: stop
    (1.371, 0.617, (1.566, 61.1)),
    (3.832, 0.205, None),
    (3.44, 0.25, (1.64, 23.3)),
    (1.979, 0.168, None),  # 5
    (-7.366, 0.544, (1.544, 55.9)),
    (-0.737, 0.15, None),
    (-0.544, 0.27, (1.64, 23.3)),
    (-0.671, 0.351, None),
    (-1.54, 0.345, (1.544, 55.9)),  # 10
    (3.789, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.299, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14146, -3.141e-02, 2.0453e-01, -7.2649e-01, 1.0597e+00, -3.5984e-01, -3.8798e-01, 0.0),
    3: (-1.0, -1.6154e-01, 1.1064e-01, -3.3423e-01, -2.6321e-01, 8.7194e-01, -8.1092e-01, 0.0),
    4: (-10.886, -5.734e-01, 2.7745e-01, -1.3298e+00, 1.5761e+00, 4.6895e-01, -1.1689e+00, 0.0),
    5: (-2.6522, -4.1738e-01, 3.2427e-01, -5.8923e-01, 1.6144e-01, 1.0373e+00, -8.2685e-01, 0.0),
    6: (-5.0219, -1.1724e-01, 2.7039e-01, 8.3476e-02, -3.9186e-01, -1.2828e+00, 3.4262e+00, -2.1683e+00),
    7: (-0.56961, 6.8319e-01, -2.3378e-01, 8.5827e-02, 2.9671e-01, -3.6318e-01, 1.8045e-01, -1.757e-02),
    8: (-2.159, 7.562e-01, -8.578e-01, 7.8681e-01, -6.529e-01, 2.0263e-01, 2.0209e-01, -1.8528e-01),
    9: (-2.3135, 3.7067e-01, -3.1413e-01, 1.8471e-01, 5.6628e-02, -7.8348e-02, -4.4308e-02, 3.2821e-02),
    10: (-17.042, -1.5086e-01, 1.0374e-01, -9.373e-02, 4.8269e-02, 2.5056e-02, -3.0686e-02, 7.253e-03),
    11: (-0.29402, -1.4055e-01, 6.7994e-02, -3.9761e-02, 1.329e-02, -1.3013e-03, -5.184e-04, 1.0914e-04),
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
