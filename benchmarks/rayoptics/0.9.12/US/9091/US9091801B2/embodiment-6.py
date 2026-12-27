"""US9091801B2/embodiment-6: miniature camera lens, 5 elements, 3.86 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.86 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.714, 0.539, (1.544, 55.9)),
    (47.877, 0.126, None),
    (-2.595, 0.29, (1.634, 23.8)),
    (-2.18, 0.1, None),  # 5
    (-65.36, 0.266, (1.65, 21.4)),
    (3.899, 0.458, None),
    (2.594, 0.503, (1.53, 55.8)),
    (3.001, 0.587, None),
    (2.081, 0.7, (1.535, 55.7)),  # 10
    (1.399, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.3668, 3.7144e-03, 6.7368e-02, -4.0678e-01, 5.959e-01, -4.3179e-01, -2.9605e-02),
    3: (-1.0, -1.9761e-01, -1.6892e-01, 8.761e-01, -1.8511e+00, 1.4212e+00, -2.668e-01),
    4: (6.4242, -7.6204e-02, 2.7373e-01, 2.8409e-01, -1.4226e+00, 1.1959e+00, 0.0),
    5: (0.62034, 1.6889e-01, 1.2361e-01, -5.27e-01, 2.2688e-01, 6.1489e-02, 0.0),
    6: (-15.0, 1.0817e-01, -1.2078e-01, -2.8019e-01, 2.7698e-01, -1.6957e-02, 0.0),
    7: (-15.0, -3.191e-02, 8.9723e-02, -1.3128e-01, -1.5807e-02, 2.138e-01, -9.8328e-02),
    8: (-1.0, -1.1713e-01, 8.6996e-02, -7.9216e-02, 4.1529e-02, -1.9179e-02, 4.2072e-03),
    9: (1.4803, -1.612e-01, 1.1499e-01, -5.6002e-02, 9.957e-03, 7.8294e-04, -3.9e-04),
    10: (-0.49106, -2.4438e-01, 2.8217e-02, 1.3556e-02, -3.1072e-03, -4.0597e-05, 2.6465e-05),
    11: (-0.84133, -2.1673e-01, 7.1607e-02, -1.9895e-02, 3.503e-03, -3.5217e-04, 1.5497e-05),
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
