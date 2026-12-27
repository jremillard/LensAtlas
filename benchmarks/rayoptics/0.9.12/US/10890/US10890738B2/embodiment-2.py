"""US10890738B2/embodiment-2: miniature camera lens, 5 elements, 6.78 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.78 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.609, None),  # 1: stop
    (1.89, 1.144, (1.534, 55.9)),
    (-16.818, 0.137, None),
    (53.769, 0.327, (1.614, 26)),
    (3.181, 0.364, None),  # 5
    (0.0, 0.179, None),
    (-16.619, 0.2, (1.66, 20.3)),
    (17.401, 0.29, None),
    (-40.394, 1.823, (1.634, 23.8)),
    (-6.987, 0.743, None),  # 10
    (3.075, 0.3, (1.529, 45.4)),
    (1.822, 0.7, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.648, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.050299, 4.4518e-04, 1.4542e-03, -1.8021e-03, 1.1795e-03, -4.0405e-04, 0.0, 0.0),
    3: (0.0, 1.6863e-02, 1.9606e-03, -1.2065e-02, 6.3304e-03, -9.9155e-04, 0.0, 0.0),
    4: (90.0, 1.7685e-03, 3.927e-02, -5.1124e-02, 2.9712e-02, -5.9434e-03, 4.3113e-04, 0.0),
    5: (-41.855, 1.4811e-01, -1.6296e-01, 2.5555e-01, -2.1881e-01, 9.0036e-02, 0.0, 0.0),
    7: (-77.113, -1.1947e-01, 2.6445e-01, -1.9864e-01, 5.1611e-02, 3.4658e-03, 0.0, 0.0),
    8: (0.0, -1.2878e-01, 2.9365e-01, -1.8088e-01, 1.7241e-02, 3.0608e-02, -1.2188e-02, 0.0),
    9: (0.0, -5.2626e-02, 6.4756e-02, -1.3816e-02, -1.7852e-02, 1.8128e-02, -5.6285e-03, 0.0),
    10: (-1.0, -2.4833e-02, 1.3125e-02, -1.4166e-03, -1.6862e-03, 9.3811e-04, -1.4177e-04, 0.0),
    11: (-3.2399, -2.2659e-01, 8.1188e-02, -3.6242e-03, -1.0002e-02, 4.1891e-03, -6.9205e-04, 4.1855e-05),
    12: (-1.2375, -2.3911e-01, 1.1894e-01, -4.3312e-02, 1.0798e-02, -1.7883e-03, 1.7988e-04, -8.2941e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
