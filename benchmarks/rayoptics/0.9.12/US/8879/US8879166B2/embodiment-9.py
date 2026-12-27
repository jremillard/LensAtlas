"""US8879166B2/embodiment-9: miniature camera lens, 6 elements, 3.9 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.9 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.725, 0.51, (1.53, 55.8)),  # 1
    (-14.834, -0.035, None),
    (0.0, 0.125, None),  # 3: stop
    (-3.214, 0.24, (1.634, 23.8)),
    (-32.705, 0.062, None),  # 5
    (2.06, 0.285, (1.608, 25.7)),
    (1.871, 0.365, None),
    (20.986, 0.438, (1.544, 55.9)),
    (-68.864, 0.245, None),
    (-3.241, 0.485, (1.544, 55.9)),  # 10
    (-1.185, 0.349, None),
    (9.69, 0.514, (1.53, 55.8)),
    (1.213, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.9451, 1.0141e-01, -1.4923e-01, 3.2156e-01, -6.5465e-01, 5.9508e-01, -2.2109e-01),
    2: (-1.0, -8.6152e-02, 1.6945e-02, 1.8698e-01, -5.6535e-01, 6.8494e-01, -3.3023e-01),
    4: (-3.1599, 1.3487e-01, -1.1865e-01, 2.1845e-01, -4.4278e-01, 6.8577e-01, -4.5621e-01),
    5: (-30.0, 4.334e-02, -3.7184e-02, -9.1713e-02, 6.9942e-03, 1.2791e-01, -1.7873e-01),
    6: (2.8972, -3.2348e-01, 7.8069e-02, -2.6308e-01, 3.1632e-01, -2.4569e-01, 0.0),
    7: (1.9348, -1.7913e-01, -1.2206e-02, -2.1231e-03, 6.2994e-02, -6.0347e-02, 3.0866e-03),
    8: (3.0, -8.1726e-02, -1.503e-02, 9.7706e-03, 7.2151e-03, 7.1867e-03, -4.1367e-03),
    9: (3.0, -3.5489e-02, -6.1115e-02, -1.5002e-02, 7.9002e-03, 2.7177e-03, 4.9159e-03),
    10: (-1.3271, 1.3955e-01, -4.6787e-03, -1.581e-01, 1.3307e-01, -5.955e-02, 1.2093e-02),
    11: (-4.8742, -3.1354e-02, 1.391e-01, -1.0835e-01, 3.3866e-02, -4.3712e-03, 9.8286e-06),
    12: (-1.0, -9.3221e-02, -1.8133e-02, 2.6921e-02, -7.7182e-03, 7.419e-04, 8.0095e-07),
    13: (-5.664, -7.8001e-02, 2.5371e-02, -7.2074e-03, 1.3922e-03, -1.751e-04, 1.0719e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
