"""US9030760B2/embodiment-3: miniature camera lens, 4 elements, 1.65 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.65 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.995, 0.309, (1.542, 62.9)),  # 1
    (4.928, 0.007, None),
    (0.0, 0.17, None),  # 3: stop
    (32.0, 0.219, (1.65, 21.4)),
    (1.932, 0.123, None),  # 5
    (73.463, 0.484, (1.535, 55.7)),
    (-0.298, 0.031, None),
    (-2.345, 0.2, (1.535, 55.7)),
    (0.371, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.264, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.3732, -6.2222e-02, -1.4826e-01, -2.2748e+01, 2.1886e+02, -9.4419e+02, 1.3137e+03, 0.0),
    2: (44.239, -6.8262e-01, -5.8744e+00, 1.5494e+02, -2.1403e+03, 1.2652e+04, -2.7264e+04, 0.0),
    4: (-90.0, -2.016e+00, 5.8083e+00, -1.0796e+02, 5.8387e+02, -1.0145e+03, 0.0, 0.0),
    5: (3.0991, -1.5502e+00, 7.022e+00, -5.1092e+01, 1.502e+02, -1.6013e+02, 0.0, 0.0),
    6: (90.0, -1.035e+00, 1.9075e+01, -1.5154e+02, 8.012e+02, -2.6702e+03, 4.9602e+03, -3.9405e+03),
    7: (-4.5638, -3.1737e+00, 3.3212e+01, -2.1775e+02, 8.7601e+02, -1.8863e+03, 2.007e+03, -8.3375e+02),
    8: (-90.0, 1.1137e+00, -1.0882e+01, 3.9393e+01, -8.0183e+01, 9.9149e+01, -6.7868e+01, 1.8964e+01),
    9: (-7.0432, -3.1834e-01, -3.6954e-01, 1.4151e+00, -1.5206e+00, -2.8499e-03, 9.5608e-01, -4.3035e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
