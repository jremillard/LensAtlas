"""US8743486B2/embodiment-5: miniature camera lens, 3 elements, 3.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.3 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.285, 0.533, (1.566, 61.1)),  # 1
    (5.487, 0.05, None),
    (0.0, 0.586, None),  # 3: stop
    (2.963, 0.3, (1.544, 55.9)),
    (2.905, 0.246, None),  # 5
    (-6.969, 1.5, (1.65, 21.4)),
    (4.301, 0.2, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.171, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.40889, -1.6026e-02, 3.9549e-02, -1.8814e-01, -1.4624e-01, 8.3796e-01, -9.0424e-01),
    2: (5.0, -5.5143e-02, -1.1392e-01, 1.4303e-02, 2.969e-01, -1.2189e+00, 3.8979e-01),
    4: (-20.0, -1.9045e-01, 1.514e-01, -5.5467e-01, 2.421e-01, 7.8006e-02, -1.4776e+00),
    5: (-20.0, -3.1535e-01, 1.7695e-01, -2.4023e-01, -1.5992e-01, -1.8752e-01, -4.4441e-01),
    6: (50.0, -3.4277e-01, -7.2008e-04, -4.4333e-01, 5.6095e-01, 3.0095e-01, -2.051e+00),
    7: (1.4798, -7.5788e-02, -1.3851e-03, -1.514e-03, 9.6256e-05, 3.1423e-04, -6.5898e-05),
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
