"""US9244254B2/example-2: miniature camera lens, 3 elements, 2.47 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.47 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.02, 0.42, (1.5438, 55.6)),  # 1: stop
    (1.96, 0.227, None),
    (51.688, 0.255, (1.5346, 56.1)),
    (-11.929, 0.418, None),
    (1.982, 0.913, (1.5346, 56.1)),  # 5
    (1.727, 0.12, None),
    (0.0, 0.15, (1.5168, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.979e-03, 9.314e-01, -3.997e+00, -1.952e+01, 7.79e+01, 3.143e+02, -1.106e+03),
    2: (0.0, -2.583e-02, -5.949e-02, 3.212e+00, -1.09e+01, -2.567e+01, 1.293e+02, -1.255e+02),
    3: (0.0, -9.314e-01, 4.109e+00, -1.701e+01, 3.585e+01, -1.946e+01, 7.63e+00, -9.161e+01),
    4: (0.0, -1.045e+00, 3.075e+00, -7.237e+00, 1.033e+01, -2.013e+00, 2.068e+00, -3.957e+00),
    5: (0.0, -6.501e-01, 3.372e-01, -1.562e-01, -2.154e-01, 3.1e-01, 1.855e-02, -6.969e-02),
    6: (0.0, -2.523e-01, 1.929e-02, 3.111e-02, -1.193e-02, -7.721e-03, 5.284e-03, -8.925e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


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
