"""US11480757B2/embodiment-6: telephoto lens, 3 elements, 28.15 mm, f/3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 28.15 / 3.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.324, 1.596, (1.566, 37.4)),  # 1
    (-183.194, 0.05, None),
    (9.342, 1.341, (1.614, 26)),
    (3.724, 1.239, None),
    (121.31, 0.997, (1.804, 46.6)),  # 5
    (-19.961, -0.293, None),
    (0.0, 5.343, None),  # 7: stop
    (0.0, 13.007, (1.772, 49.6)),
    (0.0, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 9.539, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.13564, 4.5994e-04, -1.5359e-04, 3.1068e-05, -3.6329e-06, 2.4551e-07, -9.1047e-09, 1.3982e-10),
    2: (0.0, -2.6639e-03, 7.5882e-04, -7.741e-05, 3.747e-06, -4.7394e-08, -3.12e-09, 1.0018e-10),
    3: (0.0, -7.5803e-03, 1.1295e-03, -1.0125e-04, 4.6834e-06, -5.8517e-08, -3.3361e-09, 1.055e-10),
    4: (-0.60035, -6.6997e-03, 4.7724e-04, -1.9961e-05, -1.5069e-06, 2.5552e-07, -1.3376e-08, 2.5309e-10),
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
