"""US12782688B2/embodiment-5: wide-angle lens, 9 elements, 6.29 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 6.29 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (212.7259, 2.359, (1.617, 53.9)),  # 1
    (4.6711, 1.805, None),
    (0.0, 0.022, None),
    (41.9988, 3.052, (1.697, 16.3)),
    (-52.3872, -0.062, None),  # 5
    (0.0, 0.406, None),  # 6: stop
    (-11.105, 3.09, (1.805, 25.5)),
    (179.9611, 0.1, None),
    (37.9997, 1.725, (1.804, 46.6)),
    (-14.8387, -0.655, None),  # 10
    (0.0, 0.705, None),
    (12.5103, 3.473, (1.772, 49.6)),
    (-14.1294, 0.199, None),
    (-90.9091, 4.526, (1.544, 56)),
    (-6.1957, 0.03, (1.485, 53.2)),  # 15
    (-6.1957, 0.929, (1.66, 20.4)),
    (306.5627, 1.347, None),
    (23.3886, 1.56, (1.639, 23.5)),
    (-213.6451, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),  # 20
    (0.0, 4.481, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (51.4122, -1.006e-03, 1.377e-04, -6.555e-05, 1.396e-05, -1.565e-06, 8.451e-08, -1.635e-09),
    5: (-78.4455, -1.215e-03, 3.812e-04, -1.425e-04, 2.778e-05, -2.857e-06, 1.382e-07, -2.046e-09),
    14: (90.0, -5.162e-04, 5.745e-06, -5.581e-07, 2.21e-08, -3.98e-10, 0.0, 0.0),
    15: (0.286119, 1.253e-03, -2.236e-04, 1.808e-05, -7.287e-07, 1.484e-08, -9.577e-11, 0.0),
    16: (0.286119, 1.253e-03, -2.236e-04, 1.808e-05, -7.287e-07, 1.484e-08, -9.577e-11, 0.0),
    17: (83.72, -1.37e-03, 5.514e-06, 1.827e-07, 1.814e-08, -1.774e-09, 3.079e-11, 0.0),
    18: (-72.3153, -2.59e-03, -6.087e-05, 4.196e-07, 7.741e-08, -1.298e-10, -9.222e-12, -7.111e-13),
    19: (90.0, -1.604e-03, -3.671e-05, 2.294e-06, -1.379e-08, -1.176e-09, 6.257e-11, -9.909e-13),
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
