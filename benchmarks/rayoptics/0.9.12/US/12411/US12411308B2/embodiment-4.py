"""US12411308B2/embodiment-4: wide-angle lens, 6 elements, 1.63 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.63 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.185, 1.689, (1.544, 56)),  # 1
    (2.186, 1.507, None),
    (-15.275, 2.929, (1.661, 20.4)),
    (-7.742, 0.439, None),
    (0.0, 0.218, None),  # 5: stop
    (-4.1, 0.909, (1.773, 49.6)),
    (-2.469, 0.093, None),
    (3.443, 1.635, (1.544, 56)),
    (-2.548, 0.097, None),
    (-3.197, 0.528, (1.661, 20.4)),  # 10
    (2.982, 0.1, None),
    (3.144, 1.595, (1.544, 56)),
    (-10.264, 0.334, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.24, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.9727e-03, -2.2374e-04, 6.4865e-06, -9.0668e-08, 1.764e-10, 6.8234e-12),
    2: (0.0, -1.1483e-03, -1.198e-03, 1.3153e-03, -2.5137e-04, -1.8944e-06, -7.0882e-07),
    3: (0.0, -1.3516e-02, 2.5645e-04, 6.3664e-05, 2.0044e-05, -3.3125e-06, 3.5748e-07),
    4: (0.0, 1.1132e-02, 6.1876e-03, 1.9481e-03, -5.9241e-03, 5.7376e-03, -1.3848e-03),
    8: (0.0, -2.5656e-03, 1.303e-03, -5.2569e-04, 8.836e-05, -1.6561e-05, -1.0467e-05),
    9: (0.0, -3.6569e-03, 8.0258e-04, 2.9238e-04, -2.4644e-05, -1.5776e-05, 5.851e-07),
    10: (0.0, -1.5895e-02, -1.5669e-03, 1.2168e-03, -3.7971e-04, 1.1025e-05, 2.0975e-05),
    11: (0.0, -1.8696e-02, 3.0348e-03, 3.4769e-04, -1.9837e-04, -1.6772e-06, 9.3389e-07),
    12: (0.0, -1.4572e-02, 5.5254e-03, -8.2186e-04, 5.1995e-05, 1.7466e-06, 3.8029e-08),
    13: (0.0, 6.5642e-03, 3.558e-03, -3.3664e-04, -1.1634e-04, 1.5802e-05, 5.5785e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
