"""US10437017B2/embodiment-1: miniature camera lens, 5 elements, 5.05 mm, f/2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.05 / 2.63

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.393, None),  # 1: stop
    (1.387, 0.71, (1.544, 56)),
    (15.864, 0.208, None),
    (-8.29, 0.258, (1.639, 23.3)),
    (3.708, 0.373, None),  # 5
    (14.237, 0.304, (1.66, 20.4)),
    (205.211, 0.913, None),
    (2.311, 0.328, (1.534, 55.9)),
    (1.572, 0.33, None),
    (10.411, 0.707, (1.671, 19.5)),  # 10
    (9.002, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20155, 1.012e-02, 8.6683e-03, 1.2226e-02, -1.2597e-02, 1.3184e-02, 0.0, 0.0),
    3: (90.0, -1.7389e-02, 1.1744e-01, -1.8666e-01, 1.9918e-01, -9.732e-02, 0.0, 0.0),
    4: (-34.906, -1.5229e-02, 2.9039e-01, -4.8597e-01, 4.1104e-01, -1.8914e-01, 0.0, 0.0),
    5: (-25.16, 4.8823e-02, 4.5622e-01, -1.071e+00, 2.0249e+00, -2.1921e+00, 1.0177e+00, 0.0),
    6: (-99.0, -1.9385e-01, 2.8412e-01, -3.3355e-01, 5.398e-01, -4.7872e-01, 1.4821e-01, 0.0),
    7: (90.0, -1.6187e-01, 2.4076e-01, -2.7962e-01, 3.9112e-01, -2.7712e-01, 6.7885e-02, 0.0),
    8: (-0.92609, -2.7781e-01, 1.1944e-01, -9.3967e-02, 6.785e-02, -2.5688e-02, 4.7551e-03, -3.4164e-04),
    9: (-6.0998, -1.2379e-01, 2.1215e-02, 2.6183e-03, -4.7321e-03, 2.3385e-03, -5.6845e-04, 5.0007e-05),
    10: (-7.5834, -7.014e-02, 3.8012e-02, -1.3302e-02, 2.4302e-03, -1.8113e-04, -3.7519e-06, -3.725e-07),
    11: (12.959, -6.6193e-02, 1.5401e-02, 2.506e-03, -2.7694e-03, 7.1218e-04, -8.1892e-05, 3.4881e-06),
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
