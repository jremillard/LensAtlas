"""US9176305B2/example-1: camera lens, 6 elements, 4.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.5325, 1.75, (1.58913, 61.1)),  # 1
    (3.054, 1.5, None),
    (8.6848, 2.5, (1.883, 40.8)),
    (-19.9438, 0.25, None),
    (0.0, 0.73, None),  # 5: stop
    (-8.1639, 0.8, (1.61396, 25.5)),
    (5.8669, 0.5, None),
    (19.94, 2.95, (1.58313, 59.4)),
    (-4.1511, 0.15, None),
    (4.6963, 2.85, (1.53389, 56)),  # 10
    (-6.2612, 1.0, None),
    (-5.3917, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.2512, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 3.6733222e-02, -8.7706429e-02, 9.9773106e-02, -6.0217892e-02, 1.8644648e-02, -2.4228506e-03),
    7: (-1.0, 4.8761058e-03, -9.0798427e-03, 5.3146332e-03, 1.9700994e-03, -2.0058796e-03, 3.6311408e-04),
    10: (-1.0, -1.6150691e-03, 2.5219772e-03, -1.5149736e-03, 6.9273725e-04, -1.58581e-04, 1.9583278e-05),
    11: (-1.0, 1.3360789e-02, -1.1405448e-02, 5.00754e-03, -1.6056141e-03, 3.6356528e-04, -3.2291275e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
