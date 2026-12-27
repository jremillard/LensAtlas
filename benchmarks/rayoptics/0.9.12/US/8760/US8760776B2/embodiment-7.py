"""US8760776B2/embodiment-7: miniature camera lens, 4 elements, 1.82 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.82 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (0.74348, 0.365, (1.544, 55.9)),
    (2.22685, 0.162, None),
    (-100.0, 0.2, (1.64, 23.3)),
    (4.1359, 0.146, None),  # 5
    (-2.65267, 0.418, (1.544, 55.9)),
    (-0.40438, 0.038, None),
    (100.0, 0.2, (1.544, 55.9)),
    (0.42523, 0.3, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41168, 1.98137e-01, 4.70461e-01, 1.22314e+00, 5.27564e+00, 0.0, 0.0, 0.0),
    3: (-0.355182, 1.99304e-01, 1.49672e+00, -8.7807e+00, 7.14576e+01, 0.0, 0.0, 0.0),
    4: (1.0, -2.32416e-01, -3.43927e+00, 6.5869e+00, 8.56721e+01, -2.20165e+02, 0.0, 0.0),
    5: (50.0, 1.99956e-01, -2.89399e+00, 5.22238e+00, 0.0, 0.0, 0.0, 0.0),
    6: (22.458, 6.69439e-01, -1.56748e+00, 4.54284e+01, -3.93548e+02, 1.62067e+03, -3.42478e+03, 2.8122e+03),
    7: (-4.22861, -6.52138e-01, 1.25802e+00, 1.79997e+01, -4.33713e+01, -3.15132e+01, 1.63717e+02, -1.20649e+02),
    8: (1.0, -1.91545e+00, 7.82245e+00, -1.80499e+01, 2.79175e+01, -2.76037e+01, 1.54821e+01, -3.72149e+00),
    9: (-7.3821, -1.23744e+00, 3.76923e+00, -8.56269e+00, 1.28034e+01, -1.21136e+01, 6.476e+00, -1.45981e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
