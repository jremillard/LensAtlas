"""US9864165B2/embodiment-7: miniature camera lens, 5 elements, 6 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.512, None),  # 1: stop
    (1.39, 0.761, (1.544, 55.9)),
    (7.965, 0.2, None),
    (10.132, 0.323, (1.65, 21.4)),
    (2.62, 0.395, None),  # 5
    (3.635, 0.386, (1.544, 55.9)),
    (2.225, 0.248, None),
    (29.292, 0.354, (1.65, 21.4)),
    (-12.645, 0.733, None),
    (-2.589, 1.0, (1.65, 21.4)),  # 10
    (-6.262, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.2239, 1.425e-01, -5.7129e-02, 7.7263e-02, -7.333e-02, 4.0621e-02, -7.5905e-03),
    3: (15.29, -1.1301e-01, 2.6651e-01, -4.2341e-01, 4.2572e-01, -2.2888e-01, 4.9695e-02),
    4: (79.629, -1.566e-01, 5.1464e-01, -8.5096e-01, 9.4572e-01, -6.0571e-01, 1.5376e-01),
    5: (7.0171, -7.4315e-02, 3.2404e-01, -2.1687e-01, 2.1269e-01, -1.7233e-01, 8.6732e-02),
    6: (-90.0, -2.9217e-02, 1.3065e-02, 1.6035e-01, -1.1342e-01, 1.9941e-02, 0.0),
    7: (-16.462, -1.028e-01, 5.355e-02, 8.6923e-02, 1.6726e-02, -4.5035e-02, 0.0),
    8: (90.0, -6.8136e-02, -1.7039e-01, 2.6702e-01, -3.9797e-02, -6.8867e-02, 2.4255e-02),
    9: (89.547, 2.5566e-02, -1.2301e-01, 1.9962e-01, -1.2208e-01, 3.2143e-02, -3.2206e-03),
    10: (2.2965, -6.7369e-02, 3.0913e-02, -1.2877e-02, 9.551e-03, -3.6212e-03, 1.1188e-03),
    11: (5.1296, -8.7911e-02, 2.9413e-02, -1.1019e-02, 2.9822e-03, -5.0165e-04, 3.3399e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
