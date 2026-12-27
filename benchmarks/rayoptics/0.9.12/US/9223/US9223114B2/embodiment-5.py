"""US9223114B2/embodiment-5: wide-angle lens, 5 elements, 2.4 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.4 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.593, 0.34, (1.544, 55.9)),  # 1
    (3.27, 0.134, None),
    (0.0, 0.177, None),  # 3: stop
    (-32.164, 0.331, (1.544, 55.9)),
    (-17.339, 0.05, None),  # 5
    (1.908, 0.236, (1.544, 55.9)),
    (2.12, 0.204, None),
    (-2.732, 0.826, (1.544, 55.9)),
    (-0.972, 0.03, None),
    (1.514, 0.563, (1.65, 21.4)),  # 10
    (0.782, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.8518, -1.1491e-02, 6.9009e-01, -3.4472e+00, 8.6285e+00, -1.1351e+01, 5.5859e+00, 0.0),
    2: (1.6657, -3.4212e-02, 1.9009e-02, -1.0099e+00, 2.2205e+00, -4.8591e+00, 4.9804e+00, 0.0),
    4: (-70.0, 2.2715e-03, -7.674e-01, 1.0166e+00, -1.609e+00, 2.9565e+00, -8.8194e+00, 0.0),
    5: (-1.0, -1.7789e-01, -9.2186e-01, 5.8108e+00, -1.9353e+01, 3.4647e+01, -3.1628e+01, 1.1506e+01),
    6: (-9.2978, -3.8017e-01, 2.2958e-01, -1.0056e+00, 1.8879e+00, -1.2728e+00, 3.122e-01, -3.7968e-02),
    7: (-0.1761, -1.3521e-01, -2.7973e-01, 4.8745e-01, -4.7526e-01, 3.4418e-01, -2.6183e-01, 8.7605e-02),
    8: (-30.0, 1.3762e-01, -3.032e-01, 5.3275e-01, -4.6642e-01, 1.2412e-01, 1.8066e-02, -7.9881e-03),
    9: (-1.1296, 1.514e-01, -4.1634e-01, 6.0204e-01, -5.9194e-01, 4.0023e-01, -1.4625e-01, 2.0994e-02),
    10: (-0.37484, -3.0961e-01, 9.1606e-03, 2.5548e-02, 6.6908e-03, -8.5672e-03, -2.3554e-03, 1.42e-03),
    11: (-3.3283, -1.3591e-01, 4.8657e-02, -9.5843e-03, 4.8556e-04, 3.1121e-05, 1.3461e-07, -2.073e-10),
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
