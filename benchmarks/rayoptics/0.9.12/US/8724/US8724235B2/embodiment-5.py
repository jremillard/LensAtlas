"""US8724235B2/embodiment-5: miniature camera lens, 3 elements, 1.71 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.71 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.39343, 0.402, (1.544, 55.9)),  # 1
    (-1.60069, -0.048, None),
    (0.0, 0.374, None),  # 3: stop
    (-0.32776, 0.233, (1.64, 23.3)),
    (-0.42059, 0.04, None),  # 5
    (1.72482, 0.48, (1.544, 55.9)),
    (1.44933, 0.2, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.1, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-30.6219, 8.68037e-01, -9.26242e+00, 3.15216e+01, -8.34567e+01, 0.0, 0.0),
    2: (0.0, -1.08757e+00, 1.6045e+00, -1.75517e+01, 6.85792e+01, 0.0, 0.0),
    4: (-1.56705, -1.19908e+00, 1.44074e+01, 4.23773e+01, -2.74531e+02, -3.92894e+01, 0.0),
    5: (-2.14534, -1.07927e+00, 8.62823e+00, 1.35041e+01, -5.65339e+01, -2.02685e+00, 0.0),
    6: (-26.388, 4.28386e-02, -1.39005e-01, 7.96876e-02, 4.82155e-02, -3.2329e-02, 0.0),
    7: (-34.5754, -3.77127e-01, 6.67e-01, -9.33889e-01, 7.30652e-01, -3.4859e-01, 8.67165e-02),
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
