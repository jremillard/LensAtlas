"""US10627603B2/embodiment-6: miniature camera lens, 6 elements, 7.49 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.49 / 2.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.774, None),  # 1: stop
    (2.137, 0.786, (1.544, 55.9)),
    (5.489, 0.327, None),
    (18.877, 0.414, (1.544, 55.9)),
    (-6.265, 0.288, None),  # 5
    (-31.104, 0.22, (1.669, 19.5)),
    (4.384, 1.94, None),
    (16.578, 0.665, (1.65, 21.5)),
    (-26.935, 0.156, None),
    (49.744, 0.22, (1.534, 55.9)),  # 10
    (2.596, 0.35, None),
    (2.303, 0.346, (1.669, 19.5)),
    (2.755, 0.35, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 1.012, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.06349, -1.6453e-03, 1.2902e-03, 1.1372e-04, -3.1875e-05, 4.4192e-05, 0.0, 0.0),
    3: (-8.9813, 1.2658e-03, 7.779e-03, -1.3926e-03, 2.6493e-04, -8.9443e-05, 0.0, 0.0),
    4: (4.8279, -5.4437e-03, 1.6207e-02, -8.7291e-03, 2.0942e-03, -4.9877e-04, 8.3949e-05, 0.0),
    5: (-32.331, 1.6431e-02, -9.008e-03, 2.2109e-03, -8.3294e-04, 3.2274e-04, -3.8945e-05, 0.0),
    6: (-89.657, 2.9887e-02, -7.0123e-02, 7.1515e-02, -4.0006e-02, 1.302e-02, -2.0142e-03, 0.0),
    7: (-0.31584, 1.2071e-02, -3.9322e-02, 4.6274e-02, -1.8329e-02, 2.8713e-03, 0.0, 0.0),
    8: (90.0, -3.3051e-02, 8.964e-03, -1.0605e-02, 3.6016e-03, -7.1092e-04, 0.0, 0.0),
    9: (-47.778, -2.5931e-02, -3.3878e-02, 3.5537e-02, -1.9564e-02, 5.474e-03, -7.9429e-04, 5.0555e-05),
    10: (-90.0, -8.0791e-02, -8.3857e-02, 9.9618e-02, -4.6568e-02, 1.0617e-02, -1.0365e-03, 2.267e-05),
    11: (-9.2444, -9.1389e-02, 2.8831e-02, -7.6174e-03, 1.9115e-03, -4.0597e-04, 5.8258e-05, -3.7664e-06),
    12: (-4.4358, -1.5041e-01, 1.0248e-01, -5.1324e-02, 1.4357e-02, -2.2166e-03, 1.8133e-04, -6.2423e-06),
    13: (-10.087, -1.148e-01, 6.5741e-02, -2.7661e-02, 6.5049e-03, -7.9436e-04, 4.247e-05, -4.448e-07),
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
