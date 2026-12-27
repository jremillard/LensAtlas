"""US9429735B2/embodiment-2: miniature camera lens, 4 elements, 5.55 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.55 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.222, 0.75, (1.544, 55.9)),  # 1
    (-14.746, -0.092, None),
    (0.0, 1.006, None),  # 3: stop
    (7.976, 1.919, (1.65, 21.5)),
    (2.33, 0.277, None),  # 5
    (4.521, 2.5, (1.544, 55.9)),
    (-1.278, 0.07, None),
    (2.914, 0.6, (1.535, 55.7)),
    (0.903, 1.0, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-24.222, -8.0814e-03, -2.6431e-03, 2.8629e-04, -2.9187e-04, 0.0, 0.0),
    2: (56.116, -2.5733e-02, 3.3161e-03, -1.0385e-03, 3.427e-05, 0.0, 0.0),
    4: (0.0, -3.1011e-02, 2.7457e-03, 8.4116e-04, -3.2717e-04, -7.5006e-05, 3.4137e-05),
    5: (-3.8171, -1.6005e-02, -1.6018e-03, 1.2236e-03, -2.7477e-04, 2.9149e-05, 9.9425e-07),
    6: (0.062622, -1.4079e-02, -5.3609e-03, 3.9704e-04, 3.7023e-04, -2.154e-05, -3.4184e-06),
    7: (-3.6508, -1.0884e-02, -5.3338e-03, 2.6413e-03, -6.1543e-04, 8.0636e-05, -2.994e-06),
    8: (-34.65, -9.5129e-03, -1.3764e-02, 5.42e-03, -8.0889e-04, 4.3918e-05, 0.0),
    9: (-4.1313, -3.6008e-02, 3.4877e-03, 2.1474e-05, -4.9431e-05, 3.448e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
