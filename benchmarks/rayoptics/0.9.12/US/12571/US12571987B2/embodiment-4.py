"""US12571987B2/embodiment-4: camera lens, 4 elements, 18.001 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18.001 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.628, 0.969, (1.498, 81.6)),  # 1: stop
    (-34.625, 0.254, None),
    (24.406, 0.4, (1.629, 35.7)),
    (8.258, 0.1, None),
    (9.67632, 0.4, (1.537, 55.7)),  # 5
    (14.0332, 0.1, None),
    (2.98431, 0.8, (1.667, 20.4)),
    (2.30738, 1.0, None),
    (0.0, 2.5, (1.518, 64.2)),
    (0.0, 11.5, (1.518, 64.2)),  # 10
    (0.0, 3.0, (1.518, 64.2)),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6
    5: (4.89320034, 2.643782e-03, -2.24367e-04),
    6: (18.18801156, 4.347627e-03, -2.907e-04),
    7: (-1.511431563, 3.472447e-03, 1.343e-04),
    8: (-1.24492589, 4.113889e-03, 4.79743e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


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
