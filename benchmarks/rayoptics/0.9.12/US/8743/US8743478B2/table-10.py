"""US8743478B2/table-10: miniature camera lens, 5 elements, 4.53 mm, f/3.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.53 / 3.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.51416, 0.577, (1.544, 55.9)),  # 1
    (17.54386, 0.074, None),
    (0.0, 0.102, None),  # 3: stop
    (17.737217, 0.3, (1.634, 23.8)),
    (2.208734, 0.189, None),  # 5
    (-15.360763, 0.78, (1.544, 55.9)),
    (-2.790952, 0.287, None),
    (12.987013, 0.4, (1.607, 26.6)),
    (-90.09009, 0.559, None),
    (-10.474284, 0.867, (1.535, 56.3)),  # 10
    (2.581608, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.433467, -4.31086e-03, 1.17717e-02, -2.12038e-02, 3.6617e-02, -1.25855e-02, 0.0, 0.0),
    2: (-15.5764, -1.92155e-02, 2.62316e-02, 3.7966e-02, -8.77626e-02, 4.73149e-02, 0.0, 0.0),
    4: (-222.007, -1.46656e-01, 1.43155e-01, -1.78028e-01, 3.53989e-01, -4.03871e-01, 0.0, 0.0),
    5: (1.36817, -1.38578e-01, 8.33036e-02, -1.57603e-02, -2.21605e-02, 2.34487e-01, 0.0, 0.0),
    6: (-20.0, -8.33916e-02, -2.05246e-01, 5.19052e-01, -1.21057e+00, 1.39276e+00, 0.0, 0.0),
    7: (-3.38929, -1.09889e-01, -3.96557e-02, 5.13883e-02, -7.41303e-03, 1.00431e-02, 0.0, 0.0),
    8: (-20.0, -4.83088e-02, -4.77036e-02, 8.46369e-02, -1.69914e-02, -1.09091e-02, 3.31574e-03, 0.0),
    9: (20.0, -3.12307e-02, -2.99784e-02, 7.67749e-02, -4.2853e-02, 1.23684e-02, -1.91642e-03, 0.0),
    10: (-20.0, -1.98321e-01, 3.36464e-02, 1.88927e-02, -2.75259e-03, -3.93993e-03, -8.14534e-04, 8.6702e-04),
    11: (-10.5408, -9.13884e-02, 2.78482e-02, -6.62067e-03, 7.01131e-04, 2.85277e-05, -2.24962e-05, 2.18414e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
