"""US12838413B2/table-10: camera lens, 7 elements, 5.7 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 5.7 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.64, 1.49, (1.77, 49.5)),  # 1
    (4.07, 5.56, None),
    (-17.66, 5.81, (1.81, 41)),
    (-14.07, 0.54, None),
    (20.52, 4.58, (1.52, 64.2)),  # 5
    (12.23, 2.23, None),
    (17.92, 4.47, (1.73, 54.7)),
    (-17.92, 0.2, None),
    (0.0, 2.11, None),  # 9: stop
    (10.81, 4.2, (1.57, 71.3)),  # 10
    (-10.81, 0.6, (1.74, 27.8)),
    (8.22, 2.32, None),
    (12.37, 3.5, (1.59, 67)),
    (-12.05, 4.0, None),
    (0.0, 0.3, (1.52, 64.2)),  # 15
    (0.0, 1.77, None),
    (0.0, 0.5, (1.52, 64.2)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.32, -5.64e-04, 3.37e-06, -1.02e-08),
    2: (-1.0, 9.12e-05, -5.45e-06, -1.8e-08),
    13: (-1.5, -1.99e-05, 1.61e-06, -6.28e-08),
    14: (-8.42, -3.04e-04, 6.2e-06, -1.5e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 11, 7: 13}  # number: front surface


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
# From surface 14, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[13:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
