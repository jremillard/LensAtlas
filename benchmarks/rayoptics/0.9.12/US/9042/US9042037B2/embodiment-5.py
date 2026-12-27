"""US9042037B2/embodiment-5: miniature camera lens, 4 elements, 2.03 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.03 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.147, None),  # 1: stop
    (1.953, 0.73, (1.514, 56.8)),
    (-2.295, 0.309, None),
    (-0.463, 0.219, (1.639, 23.5)),
    (-0.534, 0.05, None),  # 5
    (100.0, 0.663, (1.535, 55.7)),
    (-0.701, 0.129, None),
    (-1.748, 0.25, (1.639, 23.5)),
    (1.198, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.1229, 2.326e-02, -4.1825e-02, -1.0872e+00, 1.303e+00, 3.0086e+00, -1.5222e+01, -3.1123e-01),
    3: (6.7015, -1.3349e-01, -1.752e-01, -2.9626e-02, -9.5521e-01, -8.4179e-01, 2.9528e+00, -1.1756e+00),
    4: (-1.8529, 4.4275e-02, -3.1466e-01, -1.8184e+00, 6.1054e+00, -7.9656e+00, 5.9807e-01, 5.2618e+00),
    5: (-2.0679, 8.2073e-01, -2.2808e+00, 2.2103e+00, 2.5297e-01, -1.2107e+00, -3.754e-01, 6.3727e-01),
    6: (-27.975, 7.8629e-01, -1.9165e+00, 3.8898e+00, -6.6294e+00, 7.4159e+00, -4.6871e+00, 1.228e+00),
    7: (-3.3468, 3.1592e-01, 1.3736e+00, -3.8762e+00, 3.6345e+00, -1.0688e+00, -4.708e-01, 2.869e-01),
    8: (-9.8833, 1.4817e+00, -3.5905e+00, 4.6336e+00, -4.0402e+00, 1.852e+00, -2.3855e-01, -4.5854e-02),
    9: (-0.50799, 1.1961e-01, -9.7951e-01, 1.2321e+00, -9.0578e-01, 3.9754e-01, -9.4972e-02, 9.3962e-03),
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
