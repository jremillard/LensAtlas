"""US8896936B2/embodiment-4: miniature camera lens, 5 elements, 3.51 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.51 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.019, 0.641, (1.603, 60.6)),  # 1
    (4.72, 0.062, None),
    (0.0, 0.059, None),  # 3: stop
    (-2.251, 0.265, (1.64, 23.3)),
    (-3.771, 0.3, None),  # 5
    (-4.293, 0.33, (1.64, 23.3)),
    (-6.237, 0.121, None),
    (-1.028, 0.27, (1.544, 55.9)),
    (-1.64, 0.05, None),
    (-16.154, 0.845, (1.544, 55.9)),  # 10
    (-8.358, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.411, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.3928, 3.695e-01, -2.1191e-01, 2.0713e-01, -3.4094e-01, 4.8315e-01, -8.25e-01),
    2: (-6.4806, -1.1905e-01, -1.6898e-01, -2.2297e-01, 2.111e-01, 1.3865e+00, -2.3392e+00),
    4: (-1.0, 2.5522e-01, 2.3619e-02, 2.7993e-01, -4.0495e-01, -3.8337e+00, 1.4302e+01),
    5: (-1.0, 5.026e-01, 2.4774e-01, 5.8336e-01, -1.8386e-01, 6.9581e+00, -2.9946e+00),
    6: (-18.01, -2.8108e-01, -7.0185e-02, -2.3701e+00, 6.2087e+00, -1.0927e+01, 0.0),
    7: (40.025, -1.1334e-01, -7.9578e-02, -1.1517e-02, -7.4028e-02, 1.0039e-01, 8.9569e-02),
    8: (-0.41978, 2.5637e-01, 1.53e-01, -2.2703e-01, 2.9609e-01, -1.6234e-01, 2.7045e-02),
    9: (-6.6458, -5.9628e-03, 1.5364e-01, -1.2509e-01, 5.9053e-02, -2.1543e-02, 4.5222e-03),
    10: (-1.0, -8.3416e-02, 1.285e-02, 2.1824e-02, -6.7556e-04, -1.6154e-03, -5.7964e-04),
    11: (-1.0, -4.1169e-02, -1.7045e-02, 5.4576e-03, 2.996e-05, -7.658e-04, 1.6661e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
