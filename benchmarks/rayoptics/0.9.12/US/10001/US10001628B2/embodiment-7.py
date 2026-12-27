"""US10001628B2/embodiment-7: camera lens, 6 elements, 1.998 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.998 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (61.62430692, 3.444, (1.565, 58)),  # 1
    (5.051306475, 11.307, None),
    (-29.30807508, 2.332, (1.497, 81.61)),
    (9.268775637, 2.317, None),
    (16.62741983, 18.31, (2.003, 19.32)),  # 5: stop
    (42.53643586, 0.407, None),
    (0.0, 0.0, None),
    (15.89888189, 8.589, (1.565, 58)),
    (-6.395166287, 0.063, None),
    (9.367929774, 3.875, (1.639, 44.87)),  # 10
    (-12.33074651, 0.081, None),
    (-11.7098406, 7.95, (2.003, 19.32)),
    (328.4082186, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.038, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-19.97475, -2.443943e-06, 1.317317e-09, 2.51095e-12, -1.268783e-15),
    2: (-1.066196, 1.709912e-04, 1.291454e-07, -3.628815e-09, -1.416425e-10),
    8: (-46.30995, 6.564743e-04, -1.216181e-04, 6.988306e-06, -3.062335e-07),
    9: (-0.01961243, 2.520287e-04, 6.60083e-06, -3.1218e-07, 7.20531e-09),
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
