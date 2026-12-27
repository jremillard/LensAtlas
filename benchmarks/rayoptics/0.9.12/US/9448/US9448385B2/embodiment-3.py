"""US9448385B2/embodiment-3: miniature camera lens, 6 elements, 4.2 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.2 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.347, None),  # 1: stop
    (1.785, 0.674, (1.555, 55)),
    (-39.418, 0.05, None),
    (-30.637, 0.22, (1.64, 23.3)),
    (4.076, 0.435, None),  # 5
    (8.687, 0.452, (1.544, 55.9)),
    (23.668, 0.266, None),
    (-3.318, 0.818, (1.535, 55.7)),
    (-1.472, 0.084, None),
    (4.398, 0.491, (1.583, 30.2)),  # 10
    (1.984, 0.533, None),
    (3.781, 0.38, (1.544, 55.9)),
    (1.717, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.252, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.23844, -9.1252e-03, 3.7848e-02, -9.3962e-02, 1.0478e-01, -5.4324e-02, 6.5871e-03, 0.0),
    3: (-20.0, -2.8357e-03, -6.2486e-02, 2.5994e-01, -3.6212e-01, 2.0131e-01, -3.9631e-02, 0.0),
    4: (-20.0, -2.7797e-02, -1.2425e-02, 2.9849e-01, -4.9024e-01, 3.1762e-01, -6.9039e-02, 0.0),
    5: (-16.868, -2.6838e-03, 3.8604e-02, 5.9545e-02, -1.4047e-01, 1.0635e-01, -1.5642e-02, 0.0),
    6: (-1.0, -1.4969e-01, 2.3493e-01, -1.035e+00, 2.1863e+00, -2.6065e+00, 1.6127e+00, -3.9106e-01),
    7: (-1.0, -8.6535e-02, 1.2426e-01, -3.6649e-01, 5.3949e-01, -4.5498e-01, 2.0548e-01, -3.6662e-02),
    8: (-4.8377, 1.1427e-02, 5.3795e-02, -4.2022e-02, 1.4889e-02, -2.0174e-03, 0.0, 0.0),
    9: (-2.5558, 1.1754e-02, -9.0493e-03, 1.8853e-03, 1.8151e-02, -1.3571e-02, 3.6826e-03, -3.5814e-04),
    10: (0.43237, -7.8643e-02, 1.8682e-02, -1.0607e-02, 2.0294e-03, -1.3497e-04, 0.0, 0.0),
    11: (-10.921, -3.9241e-02, 7.1215e-04, 3.6829e-03, -3.2805e-03, 1.1341e-03, -1.6797e-04, 9.0546e-06),
    12: (-19.88, -2.0851e-01, 8.861e-02, -2.3733e-02, 4.8646e-03, -6.9432e-04, 5.7587e-05, -2.0537e-06),
    13: (-7.1108, -1.2166e-01, 5.0973e-02, -1.6587e-02, 4.0264e-03, -6.2006e-04, 5.1314e-05, -1.7201e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
