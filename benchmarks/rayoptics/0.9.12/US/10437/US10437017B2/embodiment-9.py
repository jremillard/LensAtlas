"""US10437017B2/embodiment-9: miniature camera lens, 5 elements, 5.19 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.19 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.408, None),  # 1: stop
    (1.399, 0.724, (1.544, 56)),
    (10.507, 0.209, None),
    (-9.563, 0.237, (1.642, 22.5)),
    (3.874, 0.264, None),  # 5
    (0.0, 0.075, None),
    (688.857, 0.333, (1.66, 20.4)),
    (-11.938, 0.978, None),
    (2.184, 0.362, (1.511, 56.8)),
    (1.51, 0.339, None),  # 10
    (-39.496, 0.663, (1.66, 20.4)),
    (103.916, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20897, 1.0995e-02, 1.1509e-02, 1.3012e-02, -1.5546e-02, 1.4841e-02, 0.0, 0.0),
    3: (61.561, -1.7695e-02, 1.1124e-01, -1.7753e-01, 1.8094e-01, -9.1529e-02, 0.0, 0.0),
    4: (-24.95, -1.5148e-02, 2.8617e-01, -4.8742e-01, 3.9094e-01, -1.7566e-01, 0.0, 0.0),
    5: (-33.329, 4.5461e-02, 4.4508e-01, -1.0804e+00, 2.0368e+00, -2.1965e+00, 1.006e+00, 0.0),
    7: (-99.0, -1.9714e-01, 2.8634e-01, -3.2497e-01, 5.4283e-01, -4.7895e-01, 1.4808e-01, 0.0),
    8: (-99.0, -1.6002e-01, 2.3315e-01, -2.7941e-01, 3.9474e-01, -2.669e-01, 6.1849e-02, 0.0),
    9: (-1.7361, -2.7402e-01, 1.2123e-01, -9.5814e-02, 6.7509e-02, -2.5542e-02, 4.8595e-03, -3.7016e-04),
    10: (-5.2037, -1.2677e-01, 2.2166e-02, 2.2496e-03, -4.7893e-03, 2.3748e-03, -5.5315e-04, 4.8345e-05),
    11: (61.887, -6.3145e-02, 3.6785e-02, -1.2981e-02, 2.4654e-03, -1.9165e-04, -4.9096e-06, 1.108e-06),
    12: (-99.0, -6.2831e-02, 1.7402e-02, 2.2699e-03, -2.789e-03, 7.1875e-04, -8.0644e-05, 3.4282e-06),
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
