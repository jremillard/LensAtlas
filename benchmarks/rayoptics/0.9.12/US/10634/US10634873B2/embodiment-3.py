"""US10634873B2/embodiment-3: wide-angle lens, 4 elements, 1.62 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 1.62 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.093, 0.341, (1.634, 20.4)),  # 1
    (1.087, 0.177, None),
    (0.0, 0.05, None),  # 3: stop
    (-2.588, 0.401, (1.634, 20.4)),
    (-1.074, 0.711, None),  # 5
    (-0.806, 0.581, (1.634, 20.4)),
    (-0.637, 0.03, None),
    (1.619, 0.649, (1.634, 20.4)),
    (1.093, 0.549, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.10215, 1.9975e-01, 4.0285e-01, -5.3972e-01, 2.0449e+00, 0.0, 0.0, 0.0),
    2: (-16.051, 2.0097e+00, -5.0791e+00, 1.9253e+01, -9.2315e+00, 0.0, 0.0, 0.0),
    4: (6.9732, -3.8666e-02, -4.3589e+00, 4.8798e+01, -2.6927e+02, 5.256e+02, 0.0, 0.0),
    5: (-34.932, -2.9353e+00, 2.0386e+01, -1.127e+02, 3.7089e+02, -6.6034e+02, 4.6252e+02, 0.0),
    6: (-0.51586, -7.8159e-02, 9.6612e-01, -3.9972e+00, 8.4049e+00, -7.9789e+00, 2.9939e+00, 0.0),
    7: (-1.0198, 8.9721e-02, -4.3741e-01, 7.088e-01, -1.0647e+00, 7.9482e-01, -1.5188e-01, 0.0),
    8: (-1.2692, 1.1532e-02, -1.5648e-01, 1.4892e-01, -7.0741e-02, 1.6068e-02, -1.3678e-03, -3.8834e-04),
    9: (-6.9369, -1.7541e-03, -5.9643e-02, -1.4983e-02, 4.8039e-02, -2.5006e-02, 5.231e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
