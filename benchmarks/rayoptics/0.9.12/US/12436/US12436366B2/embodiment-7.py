"""US12436366B2/embodiment-7: camera lens, 5 elements, 15.8 mm, f/3.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 15.8 / 3.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.58, None),  # 1
    (4.8779, 1.98, (1.544, 56)),
    (-16.3496, 0.04, None),
    (47.7645, 0.728, (1.639, 23.5)),
    (8.2913, 0.196, None),  # 5
    (0.0, -0.04, None),  # 6: stop
    (44.6987, 0.55, (1.566, 37.4)),
    (7.7685, 2.104, None),
    (-12.4844, 0.508, (1.686, 18.4)),
    (-10.9171, -0.019, None),  # 10
    (0.0, 0.069, None),
    (2.3588, 0.584, (1.566, 37.4)),
    (2.2421, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 7.597, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0176281, -1.0862246e-03, -9.8015026e-05, 6.2508309e-06, 2.5576705e-07, 0.0, 0.0, 0.0),
    3: (40.2388, -2.7967723e-03, 2.7653132e-03, -7.1377361e-04, 8.9132781e-05, -3.7473065e-06, 0.0, 0.0),
    4: (50.2682, -3.3456485e-03, 1.9628592e-03, -5.6293076e-04, -2.9789401e-05, 1.8150826e-05, -1.3409358e-06, 0.0),
    5: (5.10806, -3.7139502e-04, 8.3393268e-04, -9.1602975e-04, 1.9102501e-05, 4.2735894e-05, -5.4720873e-06, 0.0),
    7: (90.0, -2.9042011e-03, 1.9050304e-03, -7.8588609e-04, 3.7692912e-04, -5.8379938e-05, 2.4364364e-06, 0.0),
    8: (-53.6681, 6.7922856e-03, -6.1070149e-03, 2.7250766e-03, -5.1180739e-04, 6.7742607e-05, -5.2180112e-06, 0.0),
    9: (-55.8129, 5.4752771e-02, -4.0960666e-02, 1.9949738e-02, -7.765679e-03, 1.9287398e-03, -2.6166249e-04, 1.398686e-05),
    10: (-43.6476, 4.0207353e-02, -3.2193778e-02, 1.5783215e-02, -6.3468484e-03, 1.6612323e-03, -2.3716034e-04, 1.3628114e-05),
    12: (-4.03128, -3.9342162e-02, 4.9836766e-03, 1.4383876e-03, -1.5487283e-03, 5.6309296e-04, -9.1940865e-05, 5.5068008e-06),
    13: (-6.94032, -1.185576e-02, -4.224028e-03, 3.3752896e-03, -1.2956188e-03, 3.0489549e-04, -3.9543144e-05, 2.1031335e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 12}  # number: front surface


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
