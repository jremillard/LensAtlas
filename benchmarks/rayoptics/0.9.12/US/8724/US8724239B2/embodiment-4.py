"""US8724239B2/embodiment-4: miniature camera lens, 3 elements, 1.22 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.22 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-5.5267, 0.29, (1.64, 23.3)),  # 1
    (-19.9791, 0.513, None),
    (0.0, 0.05, None),  # 3: stop
    (5.9229, 0.794, (1.544, 55.9)),
    (-0.43755, 0.05, None),  # 5
    (3.1513, 0.257, (1.634, 23.8)),
    (0.66815, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 9.26749e-01, -9.34024e-01, 4.91842e-01, 8.7407e-01, -1.04198e+00, 5.74275e-01, 0.0),
    2: (0.0, 1.40328e+00, -1.87115e-01, -5.04593e+00, 1.47873e+01, 6.94582e+00, 0.0, 0.0),
    4: (-5.83718, -7.76348e-01, 4.43581e+00, -1.2922e+02, 7.03639e+02, -2.03115e+00, 0.0, 0.0),
    5: (-0.930437, 3.16707e-01, -1.05859e+00, -6.12188e+00, 1.61533e+01, -1.66525e+01, -1.89927e+00, 0.0),
    6: (-244.11, -1.6288e+00, 2.88215e+00, -1.44315e+01, 4.14054e+01, -7.18595e+01, 8.1784e+00, 1.62863e+02),
    7: (-1.94223, -2.93034e+00, 1.10111e+01, -3.2009e+01, 5.54145e+01, -4.57952e+01, 1.61049e+00, 1.52527e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
