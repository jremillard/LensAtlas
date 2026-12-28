"""US11774729B2/table-4: wide-angle lens, 9 elements, 1.189 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.189 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.4, 0.56, (1.89, 41)),  # 1
    (4.86, 2.62, None),
    (11.67, 0.46, (1.86, 37)),
    (3.12, 3.26, None),
    (-5.4, 1.61, (1.49, 80)),  # 5
    (5.7, 0.78, None),
    (10.06, 2.06, (1.95, 32)),
    (-10.63, 4.14, None),
    (6.83, 1.88, (1.51, 83)),
    (-6.84, 0.21, None),  # 10
    (0.0, 0.01, None),  # 11: stop
    (11.36, 1.73, (1.5, 82.6)),
    (-2.66, 0.45, (1.846, 23.77)),
    (19.78, 0.17, None),
    (7.36, 1.29, (1.61, 65)),  # 15
    (-13.2, 0.09, None),
    (-11.93, 0.83, (1.65, 25)),
    (-4.02, 0.63, None),
    (0.0, 0.21, (1.52, 64)),
    (0.0, 1.65, None),  # 20
    (0.0, 0.4, (1.52, 64)),
    (0.0, 0.45, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.929e-03, -1.064e-03, 5.7306e-04, -4.426e-05),
    18: (-0.151, 1.919e-05, -1.235e-03, 5.029e-04, -3.249e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12, 7: 13, 8: 15, 9: 17}  # number: front surface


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
# From surface 18, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[17:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
