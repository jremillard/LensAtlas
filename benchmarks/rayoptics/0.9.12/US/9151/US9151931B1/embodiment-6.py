"""US9151931B1/embodiment-6: miniature camera lens, 5 elements, 4.24 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.24 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.388, None),  # 1: stop
    (1.639, 0.598, (1.544, 55.9)),
    (-18.301, 0.085, None),
    (5.992, 0.251, (1.64, 23.3)),
    (1.807, 0.62, None),  # 5
    (-16.013, 1.058, (1.544, 55.9)),
    (-8.721, 0.24, None),
    (2.115, 0.421, (1.544, 55.9)),
    (25.0, 0.632, None),
    (-2.259, 0.35, (1.535, 55.7)),  # 10
    (4.897, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.266, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.26436, -9.7662e-03, 8.1544e-02, -3.2013e-01, 7.1807e-01, -8.8369e-01, 5.6974e-01, -1.4886e-01),
    3: (0.013743, 3.0763e-02, -1.304e-02, 8.4236e-02, -1.189e-01, -2.1946e-02, 1.5519e-01, -8.8257e-02),
    4: (-1.0, -6.4787e-02, 9.3901e-02, -1.9116e-02, -9.502e-02, -1.955e-02, 1.9113e-01, -1.2617e-01),
    5: (-1.776, -3.4345e-02, 1.3652e-01, -6.938e-02, -2.3388e-02, 8.7259e-02, -1.9301e-02, -1.9914e-02),
    6: (27.613, -6.9612e-02, 8.264e-02, -2.5158e-01, 4.1579e-01, -4.0597e-01, 2.111e-01, -4.1689e-02),
    7: (17.358, -2.4972e-01, 1.7834e-01, -1.449e-01, 8.7724e-02, -3.3969e-02, 6.5146e-03, -3.787e-04),
    8: (-8.6666, -6.3616e-02, 4.7688e-02, -9.1114e-02, 6.4138e-02, -2.8848e-02, 7.653e-03, -8.3801e-04),
    9: (18.227, 6.7931e-02, -2.2074e-02, -2.3522e-02, 1.9045e-02, -5.677e-03, 7.861e-04, -4.2205e-05),
    10: (-0.23084, -6.3672e-02, 5.347e-02, 3.1224e-03, -7.7847e-03, 2.1868e-03, -2.6193e-04, 1.2088e-05),
    11: (2.5395, -1.0223e-01, 3.9647e-02, -1.0689e-02, 9.8763e-04, 1.5526e-04, -3.7033e-05, 1.9256e-06),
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
