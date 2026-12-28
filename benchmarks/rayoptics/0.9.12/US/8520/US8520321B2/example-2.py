"""US8520321B2/example-2: miniature camera lens, 4 elements, 3.679 mm, f/2.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.679 / 2.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.91786, 0.693, (1.535, 56.3)),
    (-3.01622, 0.04, None),
    (-11.2641, 0.415, (1.614, 25.6)),
    (2.59111, 0.637, None),  # 5
    (-4.85985, 0.75, (1.535, 56.3)),
    (-1.06398, 0.218, None),
    (24.60156, 0.543, (1.535, 56.3)),
    (1.07022, 0.24, None),
    (0.0, 0.1, (1.52, 64.2)),  # 10
    (0.0, 0.869, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A18
    2: (-0.203311, 0.0, -3.1173e-02, 0.0, -5.4654e-02, 0.0, 2.7609e-02, 0.0, -7.0669e-02, 0.0, 1.462e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (3.98575, 0.0, -3.7506e-02, 0.0, 2.3093e-02, 0.0, 3.3673e-02, 0.0, -7.8325e-02, 0.0, 1.4505e-02, 0.0, 0.0, 0.0, 9.587e-03, 0.0, -9.12e-03),
    4: (10.0, -8.827e-03, -1.7127e-02, -1.262e-03, 1.4033e-02, 4.6066e-02, 7.7634e-02, -5.0937e-02, -1.6743e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.144739, 1.1233e-02, -1.8959e-02, 6.6302e-02, -2.6322e-02, -3.7454e-02, 4.3008e-02, 3.4881e-02, -2.2098e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.08247, 7.727e-03, 6.6852e-02, -6.7341e-02, 1.2494e-02, 6.733e-03, -1.738e-03, 1.91e-03, -3.67e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.50499, -3.088e-03, -6.4641e-02, 8.7165e-02, -1.21029e-01, 6.9815e-02, -1.214e-03, 8.789e-03, -7.185e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-10.0, -3.0499e-02, -1.88817e-01, 7.4302e-02, -8.988e-03, 1.6392e-02, 6.76e-04, -4.966e-03, 1.088e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-6.73116, 3.7072e-02, -2.38265e-01, 1.77311e-01, -4.5915e-02, -1.1896e-02, 9.199e-03, -1.165e-03, -1.63e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
