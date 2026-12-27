"""US11467376B2/embodiment-1: telephoto lens, 3 elements, 29.02 mm, f/3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 29.02 / 3.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.223, 2.656, (1.853, 39)),  # 1
    (-99.144, 0.052, None),
    (0.0, 0.7, (1.785, 26.1)),
    (7.703, 1.594, None),
    (-7.552, 0.8, (1.544, 56)),  # 5
    (-7.019, -0.731, None),
    (0.0, 5.731, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 8.821, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.551e-05, 7.1576e-06, -2.455e-07, -9.365e-09, 0.0, 0.0, 0.0),
    2: (0.0, -1.378e-04, 4.8443e-05, -4.3983e-06, 1.0842e-07, 0.0, 0.0, 0.0),
    5: (0.0, -1.4503e-03, 2.9848e-04, -2.5255e-05, -2.9913e-07, 2.0226e-07, -1.1263e-08, 2.364e-10),
    6: (0.0, -7.2452e-04, 1.8693e-04, -1.0972e-05, -1.0198e-06, 2.2631e-07, -1.3224e-08, 3.0033e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
