"""US12461341B2/table-4: wide-angle lens, 8 elements, 6.236 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 6.236 / 1.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-119.871, 0.7, (1.6, 67)),  # 1
    (4.429, 1.652, None),
    (32.546, 2.853, (2, 16.5)),
    (203.644, 0.788, None),
    (0.0, 1.734, None),  # 5: stop
    (20.801, 2.379, (1.6, 65)),
    (-9.236, 0.057, None),
    (72.087, 2.544, (1.5, 90)),
    (-9.148, 0.057, None),
    (-11.478, 0.471, (1.8, 30)),  # 10
    (15.0, 0.855, None),
    (25.0, 3.796, (1.9, 40)),
    (-12.046, 0.057, None),
    (22.703, 3.827, (1.75, 50)),
    (-14.34, 0.057, None),  # 15
    (-22.607, 2.601, (1.8, 25)),
    (14.414, 5.572, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.48, -4.31e-04, -6.29e-06, 9.89e-07, -1.88e-08),
    7: (0.273, -2.33e-04, -4.96e-06, 5.19e-07, 4.72e-10),
    12: (-12.4, -6.18e-05, 4.16e-08, 1.7e-07, -2.06e-09),
    13: (-0.73, 9.99e-05, -9.26e-07, 6.13e-08, 5.65e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
