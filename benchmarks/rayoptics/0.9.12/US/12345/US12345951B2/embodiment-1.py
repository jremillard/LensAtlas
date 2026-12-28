"""US12345951B2/embodiment-1: wide-angle lens, 8 elements, 3.35 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 3.35 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.87, 0.5, (1.77, 50)),  # 1
    (5.64, 2.42, None),
    (10.05, 0.5, (1.5, 80)),
    (3.77, 4.29, None),
    (-6.01, 1.41, (1.5, 90)),  # 5
    (-11.62, 0.1, None),
    (90.51, 1.94, (1.8, 26)),
    (-12.95, 0.55, None),
    (0.0, 0.66, None),  # 9: stop
    (12.42, 2.5, (1.5, 90)),  # 10
    (-12.42, 0.38, None),
    (10.44, 1.95, (1.6, 70)),
    (-19.43, 0.44, None),
    (-14.3, 0.53, (2, 18)),
    (14.3, 1.32, None),  # 15
    (11.25, 2.38, (1.8, 50)),
    (-16.25, 5.63, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.426, -5.5e-04, 1.34e-05, -4.15e-07),
    17: (0.454, 2.82e-04, 5.62e-06, -1.51e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
