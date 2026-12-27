"""US9880396B2/embodiment-4: camera lens, 6 elements, 3.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (169.9384, 10.0, (1.565, 58)),  # 1
    (15.51325, 11.02325, None),
    (-46.3357, 3.107437, (1.565, 58)),
    (18.39906, 23.19827, None),
    (0.0, 10.0, (1.607, 26.6)),  # 5
    (-32.3452, 34.62396, None),
    (0.0, 2.545372, None),  # 7: stop
    (14.77181, 5.039759, (1.53, 55.8)),
    (-11.699, 0.066204, None),
    (-11.6036, 5.208305, (1.65, 21.4)),  # 10
    (-55.3321, 6.267005, None),
    (9.94388, 9.412328, (1.565, 58)),
    (18.95158, 1.2, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.487488, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (16.792694, 0.0, 0.0, 0.0, 0.0),
    8: (-0.04392, -1.27048e-06, -1.65016e-07, 8.20343e-09, -9.91702e-11),
    13: (16.605182, 5.28732e-04, -1.10341e-05, 1.21485e-06, -1.77062e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
