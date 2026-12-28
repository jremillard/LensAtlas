"""US8736986B2/embodiment-6: miniature camera lens, 2 elements, 2.87 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.87 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.675, 0.499, (1.592, 68.4)),  # 1
    (-100.0, 0.1, None),
    (0.0, 0.645, None),  # 3: stop
    (9.398, 1.056, (1.634, 23.8)),
    (4.433, 0.45, None),  # 5
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.457, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.8536, -2.9274e-02, -2.1279e-01, -4.299e-01, 6.2622e-01, -1.5695e+00, 2.0042e+00, 0.0),
    2: (50.0, -2.8652e-01, -2.3473e-01, -6.2913e-01, 3.77e+00, -2.9803e+00, -1.2483e-05, 0.0),
    4: (-49.133, -2.7943e-01, -8.1656e-02, -1.1884e+00, 3.103e+00, -4.4078e+00, -4.351e+00, 0.0),
    5: (-0.29209, -5.4008e-02, -1.0497e-01, 8.6979e-02, -5.4904e-02, 1.5792e-02, -2.6208e-03, 2.2486e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4}  # number: front surface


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
