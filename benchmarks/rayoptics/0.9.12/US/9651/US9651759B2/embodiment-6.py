"""US9651759B2/embodiment-6: miniature camera lens, 6 elements, 3.89 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.89 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.887, 0.214, (1.535, 55.7)),  # 1
    (5.455, 0.1, None),
    (0.0, 0.117, None),  # 3: stop
    (1.679, 0.647, (1.535, 55.7)),
    (-3.692, 0.1, None),  # 5
    (19.907, 0.451, (1.64, 23.3)),
    (2.534, 0.721, None),
    (-3.581, 0.257, (1.535, 55.7)),
    (-5.192, 0.037, None),
    (-3.079, 0.337, (1.64, 23.3)),  # 10
    (-3.367, 0.1, None),
    (1.38, 0.879, (1.535, 55.7)),
    (1.151, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.166, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-87.251, -1.433e-01, -1.9046e-02, 8.5666e-02, -8.3949e-03, -9.6049e-02, 5.8185e-02, 0.0),
    2: (-17.779, -2.2231e-01, 3.5246e-02, 1.1766e-01, -9.6455e-02, 0.0, 0.0, 0.0),
    4: (-1.4597, -5.4671e-02, -1.7875e-02, 4.595e-02, -8.7186e-02, 0.0, 0.0, 0.0),
    5: (-12.422, -1.2484e-01, 9.4619e-02, -8.4095e-02, -3.1584e-02, 3.5299e-02, -2.3935e-02, 0.0),
    6: (-90.0, -1.671e-01, 1.6467e-01, 9.4215e-03, -1.1881e-01, 6.5607e-02, -3.6252e-03, 0.0),
    7: (-7.7114, -1.5962e-02, -3.1341e-03, 1.5271e-01, -1.8831e-01, 1.0691e-01, -2.7535e-02, 0.0),
    8: (-46.994, -8.2084e-02, -1.8353e-02, -3.7407e-02, -9.734e-03, 8.3477e-03, 6.6073e-02, -3.9202e-02),
    9: (6.2328, -1.5565e-01, 2.9002e-03, 1.6382e-02, 2.621e-02, -7.3167e-03, -1.8921e-03, 0.0),
    10: (-88.525, -9.7199e-02, -7.5856e-02, 1.3627e-01, -4.6293e-02, -1.1375e-02, 3.2737e-03, 1.1707e-03),
    11: (1.6159, 2.3314e-02, -3.4616e-02, 2.4167e-03, 8.3492e-03, -1.2961e-03, -1.976e-03, 6.7089e-04),
    12: (-10.713, -1.1986e-01, 4.9925e-02, -3.9635e-02, 2.1234e-02, -5.8951e-03, 8.5201e-04, -5.2015e-05),
    13: (-5.641, -5.4213e-02, 2.0576e-02, -8.4859e-03, 2.28e-03, -3.7061e-04, 3.2301e-05, -1.1702e-06),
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
