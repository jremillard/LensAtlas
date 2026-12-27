"""US9036277B2/example-5: wide-angle lens, 5 elements, 2.7 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.7 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.169, 0.6, (1.535, 56.1)),  # 1
    (3.791, 0.85, None),
    (4.328, 0.6, (1.535, 56.1)),
    (1.815, 2.284, None),
    (4.078, 1.336, (1.535, 56.1)),  # 5
    (-3.905, 0.948, None),  # 6: stop
    (3.397, 1.198, (1.535, 56.1)),
    (-1.789, 0.069, None),
    (-1.687, 0.349, (1.634, 23.9)),
    (-66.371, 0.7, None),  # 10
    (0.0, 0.7, (1.517, 64.1)),
    (0.0, 1.932, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -7.831e-04, 5.038e-05),
    2: (0.0, 1.056e-02, 6.703e-04),
    3: (0.0, -4.545e-02, 3.313e-03),
    4: (0.0, -7.999e-02, 6.665e-03),
    5: (0.0, -1.669e-02, -3.93e-03),
    6: (0.0, -2.475e-02, 1.566e-03),
    7: (0.0, -2.968e-02, -4.23e-03),
    8: (0.0, 1.775e-02, 3.028e-03),
    9: (0.0, 5.003e-02, -6.319e-05),
    10: (0.0, 1.433e-02, -7.012e-03),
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
