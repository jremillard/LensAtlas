"""US9829679B2/embodiment-4: miniature camera lens, 6 elements, 4.853 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.853 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (17.61093889, 1.3, (1.544, 55.96)),
    (-4.713891104, 0.0, None),
    (0.0, 0.13, None),
    (5.339522814, 0.35, (1.642, 22.46)),  # 5
    (2.78056208, 0.323, None),
    (7.306903102, 0.789, (1.544, 55.96)),
    (-12.53571621, 0.485, None),
    (-1.958724362, 1.285, (1.544, 55.96)),
    (-2.390488568, 0.025, None),  # 10
    (2.507805473, 0.595, (1.544, 55.96)),
    (-7.073367628, 0.364, None),
    (-5.081828457, 0.448, (1.642, 22.46)),
    (4.16903487, 0.725, None),
    (0.0, 0.2, (1.517, 64.13)),  # 15
    (0.0, 1.499, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.00000000007422, -6.707218e-03, 1.365528e-03, -6.258332e-03, 6.087025e-03, -3.425526e-03, 1.008759e-03, -1.272809e-04),
    3: (-27.77007, -1.457497e-02, -2.897936e-02, 2.873704e-02, -1.670323e-02, 5.815501e-03, -1.136863e-03, 9.402654e-05),
    5: (6.624231, -1.572678e-02, -3.087097e-02, 1.311051e-02, -2.405838e-03, -5.04754e-04, 2.545168e-04, -3.511814e-05),
    6: (0.06337866, -3.986675e-02, 5.18941e-03, -8.20793e-03, 5.556497e-03, -1.976745e-03, 3.520008e-04, -2.475658e-05),
    7: (-0.694719, -2.92454e-02, 1.159449e-02, -3.301962e-03, -1.092131e-03, 8.119253e-04, -1.492821e-04, 8.891886e-06),
    8: (-0.7887069, -2.772931e-02, 3.153416e-03, 2.434411e-03, -7.959309e-04, -4.533094e-05, 4.71822e-05, -4.776312e-06),
    9: (-0.367478, 1.337101e-02, 8.165527e-04, 3.772921e-03, -1.205663e-04, -4.300978e-04, 1.021044e-04, -6.821594e-06),
    10: (-0.19243, -8.468603e-02, 5.870546e-02, -2.03574e-02, 4.456296e-03, -5.741272e-04, 3.691003e-05, -6.874752e-07),
    11: (-1.694963, 2.597001e-02, -3.076164e-02, 9.82301e-03, -1.396116e-03, 5.155947e-05, 5.81797e-06, -4.453503e-07),
    12: (0.00000000041831, 2.859859e-01, -1.666808e-01, 5.178545e-02, -9.554118e-03, 1.032047e-03, -6.013991e-05, 1.455499e-06),
    13: (-0.00000000015141, 1.883591e-01, -7.58863e-02, 1.595974e-02, -2.083287e-03, 1.747274e-04, -8.665735e-06, 1.89099e-07),
    14: (-0.052732, 4.734293e-02, -2.306273e-02, 4.151877e-03, -3.988707e-04, 2.114542e-05, -5.8115e-07, 6.32781e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
