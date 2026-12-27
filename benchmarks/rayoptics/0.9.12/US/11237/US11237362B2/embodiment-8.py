"""US11237362B2/embodiment-8: wide-angle lens, 4 elements, 0.95 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.95 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.415, 0.25, (1.545, 56.1)),  # 1
    (2.433, 0.186, None),
    (0.0, 0.113, None),  # 3: stop
    (-3.532, 0.779, (1.544, 56)),
    (-0.924, -0.174, None),  # 5
    (0.0, 0.204, None),
    (1.359, 0.95, (1.544, 56)),
    (-0.518, 0.07, None),
    (-0.363, 0.483, (1.669, 19.4)),
    (-0.728, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-57.248, 1.5088e+00, -2.6722e+00, 2.4024e+00, 5.9163e+00, -9.986e+00, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.8247e+00, 1.9419e+02, -8.3208e+03, 1.875e+05, -2.3932e+06, 1.7304e+07, -6.4545e+07, 9.4617e+07, 0.0),
    4: (0.0, 4.4956e-01, 1.2842e+01, -1.0549e+02, 2.7282e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.852e-01, 6.614e-01, 8.9218e+00, -3.9368e+01, 5.6575e+01, -2.5756e+01, 0.0, 0.0, 0.0),
    7: (-12.587, -2.6687e-02, 3.1015e+00, -2.2934e+01, 1.0063e+02, -2.6135e+02, 3.78e+02, -2.7555e+02, 7.5661e+01, 0.0),
    8: (-3.4013, -8.511e-01, -1.3524e+00, 3.1512e+01, -1.629e+02, 4.9335e+02, -9.5223e+02, 1.1207e+03, -7.1675e+02, 1.8836e+02),
    9: (-2.3332, -9.0789e-01, 5.7263e+00, -1.3653e+01, 2.0152e+01, -2.8182e+01, 2.6936e+01, 1.1454e+01, -4.1903e+01, 2.075e+01),
    10: (-0.83336, 9.85e-01, -2.0304e+00, 1.6233e+01, -6.6421e+01, 1.5441e+02, -2.1849e+02, 1.8516e+02, -8.5441e+01, 1.6239e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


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
