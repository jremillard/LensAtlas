"""US9791666B2/embodiment-6: miniature camera lens, 4 elements, 3.76 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.76 / 2.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.9, 0.886, (1.544, 55.9)),  # 1
    (-2.573, -0.131, None),
    (0.0, 0.181, None),  # 3: stop
    (-4.529, 1.228, (1.639, 23.5)),
    (5.56, 0.597, None),  # 5
    (-98.696, 0.422, (1.639, 23.5)),
    (-2.105, 0.273, None),
    (-1.169, 0.313, (1.639, 23.5)),
    (-46.895, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),  # 10
    (0.0, 0.186, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-8.6344, 1.181e-01, -1.5522e-01, 8.9876e-02, -6.2031e-02, 0.0, 0.0),
    2: (-0.16664, -4.918e-03, -4.3174e-02, 5.452e-03, 0.0, 0.0, 0.0),
    4: (7.3367, 4.6047e-02, -3.8049e-02, 2.3806e-01, -6.8427e-01, 1.0061e+00, -5.4647e-01),
    5: (-5.895, 3.8684e-02, -1.0388e-03, -8.7572e-02, 4.6237e-01, -8.0735e-01, 4.628e-01),
    6: (-1.0, -3.8483e-02, 6.3615e-02, -9.0359e-01, 1.183e+00, -7.7481e-01, 0.0),
    7: (3.2467, 2.4327e-01, 3.3698e-01, -2.4048e+00, 4.0316e+00, -3.25e+00, 1.1449e+00),
    8: (-3.3326, 4.1416e-01, -8.3842e-01, 3.2452e-01, 5.1742e-02, 2.4397e-01, -1.7814e-01),
    9: (-1.0, 2.578e-01, -6.3614e-01, 6.3318e-01, -3.57e-01, 1.1654e-01, -1.6691e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
