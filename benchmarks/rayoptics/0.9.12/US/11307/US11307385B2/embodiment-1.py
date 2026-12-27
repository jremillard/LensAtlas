"""US11307385B2/embodiment-1: wide-angle lens, 4 elements, 0.82 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 3
EPD = 0.82 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.3, 0.385, (1.545, 56.1)),  # 1
    (4.505, 0.757, None),
    (0.0, 0.05, None),  # 3: stop
    (1.982, 0.451, (1.534, 55.9)),
    (1.242, 0.043, None),  # 5
    (0.505, 0.564, (1.544, 56)),
    (-0.457, -0.238, None),
    (0.0, 0.268, None),
    (-1.424, 0.247, (1.66, 20.4)),
    (0.895, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-24.891, 9.6272e-01, -2.0758e+00, 3.9698e+00, -5.1167e+00, 4.1065e+00, -1.7948e+00, 3.162e-01),
    2: (53.515, 2.0772e+00, 1.5733e+01, -2.9497e+02, 2.426e+03, -1.0445e+04, 2.3156e+04, -2.0502e+04),
    4: (-41.192, 4.1124e-02, -1.1235e+01, 1.1066e+02, -8.909e+02, 1.5359e+03, 0.0, 0.0),
    5: (-15.944, -6.6828e+00, 3.6789e+01, -2.561e+02, 1.1269e+03, -2.6382e+03, 2.2638e+03, 0.0),
    6: (-5.8919, -9.242e-01, 2.0289e+00, -4.4042e+01, 1.3618e+02, -9.6911e+01, 0.0, 0.0),
    7: (-9.1655, 2.1002e-01, -1.147e+01, 2.4843e+01, 9.4005e+01, -4.519e+02, 4.9837e+02, 0.0),
    9: (-0.23154, 3.3284e+00, -7.3002e+01, 5.0811e+02, -1.8358e+03, 3.8795e+03, -4.7966e+03, 2.7508e+03),
    10: (-15.511, -9.8176e-01, -2.2525e+00, 3.838e+01, -1.382e+02, 2.359e+02, -2.0153e+02, 6.9672e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9}  # number: front surface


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
