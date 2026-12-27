"""US12782688B2/embodiment-8: wide-angle lens, 9 elements, 5.82 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 5.82 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.0, 1.01, (1.572, 57.5)),  # 1
    (4.2581, 1.778, None),
    (0.0, 0.324, None),
    (-15.8644, 1.555, (1.697, 16.3)),
    (-14.9154, 0.378, None),  # 5
    (0.0, -0.054, None),  # 6: stop
    (28.6692, 0.95, (1.805, 25.5)),
    (13.2215, 1.729, None),
    (354.6948, 3.075, (1.804, 46.6)),
    (-9.434, -1.264, None),  # 10
    (0.0, 2.778, None),
    (-100.0, 2.353, (1.772, 49.6)),
    (-11.2766, 0.796, None),
    (19.6418, 4.59, (1.544, 56)),
    (-8.7731, 0.03, (1.485, 53.2)),  # 15
    (-8.7731, 1.165, (1.697, 16.3)),
    (21.0901, 1.591, None),
    (7.2392, 3.152, (1.566, 37.4)),
    (12.0748, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),  # 20
    (0.0, 1.158, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (21.2542, -3.446e-04, 2.4e-04, -7.982e-05, 1.601e-05, -1.658e-06, 8.538e-08, -1.551e-09),
    5: (-6.48573, -7.415e-04, 4.326e-04, -1.655e-04, 3.216e-05, -3.143e-06, 1.388e-07, -2.13e-09),
    14: (9.12006, -2.83e-04, 1.247e-05, -8.557e-07, 2.685e-08, -4.03e-10, 0.0, 0.0),
    15: (1.31829, 1.232e-03, -2.465e-04, 1.965e-05, -7.22e-07, 1.285e-08, -7.955e-11, 0.0),
    16: (1.31829, 1.232e-03, -2.465e-04, 1.965e-05, -7.22e-07, 1.285e-08, -7.955e-11, 0.0),
    17: (-25.4555, -1.052e-03, 1.245e-05, 3.991e-07, 2.858e-08, -1.72e-09, 1.986e-11, 0.0),
    18: (-7.71619, -1.829e-04, -5.985e-05, 3.953e-07, 7.64e-08, -6.065e-10, -3.124e-11, -2.03e-13),
    19: (-17.1818, 4.989e-04, -6.52e-05, 2.2e-06, -2.246e-08, -1.274e-09, 1.021e-10, -2.349e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 12, 6: 14, 8: 16, 9: 18}  # number: front surface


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
