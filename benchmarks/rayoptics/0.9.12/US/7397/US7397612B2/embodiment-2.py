"""US7397612B2/embodiment-2: miniature camera lens, 3 elements, 2.49 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.49 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.33176, 2.611, (1.583, 30.2)),  # 1
    (0.64018, 0.453, None),
    (0.0, 0.1, None),  # 3: stop
    (3.5302, 0.773, (1.543, 60.3)),
    (-0.7959, 0.116, None),  # 5
    (-0.93578, 0.498, (1.53, 55.8)),
    (-0.94228, 0.7, None),
    (0.0, 0.3, (1.517, 64.1)),
    (0.0, 0.5, None),
    (0.0, 0.5, (1.497, 81.6)),  # 10
    (0.0, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.99044e-04, 1.79458e-03, -5.24468e-04, 7.57863e-05, 0.0, 0.0),
    2: (-0.802095, 4.98922e-01, 1.14472e+00, -4.4611e-01, 1.3151e+01, -2.39035e-06, 0.0),
    4: (0.0, -1.28846e-01, 1.01232e-01, -3.98189e-01, 7.7352e-01, 4.17264e-01, -1.76854e+00),
    5: (-0.492432, 2.35415e-03, 5.42696e-01, -1.26943e+00, 1.32146e+00, -1.00794e-02, 0.0),
    6: (0.0, 1.67401e-01, 5.69381e-01, -1.30602e-02, 1.63696e-01, 0.0, 0.0),
    7: (-1.1594, -1.53077e-02, 1.36591e-02, 1.69718e-01, 5.31748e-02, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
