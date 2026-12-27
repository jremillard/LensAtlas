"""US9036277B2/example-3: wide-angle lens, 5 elements, 2.82 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.82 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.0, 0.6, (1.535, 56.1)),  # 1
    (3.343, 0.638, None),
    (3.903, 0.6, (1.535, 56.1)),
    (1.813, 1.556, None),
    (4.338, 1.135, (1.535, 56.1)),  # 5
    (-5.834, 0.853, None),  # 6: stop
    (3.24, 1.356, (1.535, 56.1)),
    (-1.877, 0.085, None),
    (-1.83, 0.3, (1.634, 23.9)),
    (-6.42, 0.7, None),  # 10
    (0.0, 0.7, (1.517, 64.1)),
    (0.0, 2.177, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -2.242e-03, 1.294e-04),
    2: (0.0, 2.039e-03, 5.002e-04),
    3: (0.0, -5.092e-02, 3.136e-03),
    4: (0.0, -7.343e-02, 4.92e-03),
    5: (0.0, -1.474e-02, 9.732e-04),
    6: (0.0, -2.884e-02, 4.104e-03),
    7: (0.0, -2.625e-02, -2.489e-03),
    8: (0.0, 2.021e-02, 2.992e-03),
    9: (0.0, 4.532e-02, -2.776e-05),
    10: (0.0, 2.245e-02, -6.487e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
