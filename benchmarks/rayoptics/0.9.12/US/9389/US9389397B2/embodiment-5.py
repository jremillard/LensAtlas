"""US9389397B2/embodiment-5: camera lens, 6 elements, 3.855 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.855 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.21243, None),  # 1: stop
    (2.35405, 0.358984, (1.565, 58)),
    (9.38053, 0.347616, None),
    (-3.01987, 0.275724, (1.514, 56.8)),
    (-3.30736, 0.076238, None),  # 5
    (4.29953, 0.287822, (1.65, 21.4)),
    (3.55801, 0.51693, None),
    (127.0298, 0.583653, (1.514, 56.8)),
    (3.65301, 0.152718, None),
    (3.48632, 1.230082, (1.565, 58)),  # 10
    (-1.4478, 0.576011, None),
    (-2.79063, 0.402746, (1.553, 34.02)),
    (2.42439, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.367653, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (49.0, -2.34028e-02, 6.50638e-03, 9.23617e-04, -6.36186e-04, -1.14897e-05, -4.90373e-05),
    9: (-51.0, -3.92451e-02, -4.21034e-04, 2.23932e-03, -1.23239e-03, 4.29228e-06, -1.46198e-06),
    10: (-42.048747, -3.34677e-02, -7.52133e-04, -6.50117e-05, -4.05581e-07, -2.37251e-05, 2.44094e-06),
    11: (-2.750934, -5.37902e-03, -4.698e-03, 5.35571e-04, 1.32568e-04, 5.42951e-08, 1.85764e-09),
    12: (-0.999059, -8.7247e-03, 3.30683e-03, 3.28421e-04, -1.60032e-01, 0.0, 0.0),
    13: (-10.034385, -1.3908e-02, 7.04084e-04, 4.0757e-05, -7.95963e-06, 0.0, 0.0),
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
