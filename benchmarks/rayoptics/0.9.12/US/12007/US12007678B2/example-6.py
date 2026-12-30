"""Projection lens with an image inside, 25 elements, -11.13 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-113.4845, 0.0001365646, -6.427818e-07, -1.558146e-08, 1.019665e-10, 2.648913e-12, -1.81596e-14, -7.223763e-17, 1.847902e-19, 5.023282e-22, -5.656668e-23, 1.14777e-24, 1.397413e-26, -1.426149e-28, 6.818235e-31, -1.114623e-32, 8.721165e-35, 0.0, 0.0),
    2: (1.9368, 0.0001860301, -5.408699e-07, -2.181796e-08, -1.781881e-10, 7.064061e-13, 9.978711e-15, 9.847036e-16, -3.622483e-18, 1.020015e-19, -2.949407e-21, -3.428805e-23, 1.6668e-25, 1.035956e-26, -5.880761e-29, -1.180453e-31, -1.677796e-34, 0.0, 0.0),
    25: (0.0, 0.0, 2.452111e-06, 0.0, -2.337038e-09, 0.0, -5.625725e-13, 0.0, 1.121373e-15, 0.0, -1.570682e-18, 0.0, 1.095277e-21, 0.0, -1.721461e-25, 0.0, -4.271688e-29, 0.0, 4.227161e-33),
    26: (0.0, 0.0, 4.477898e-06, 0.0, -2.779232e-09, 0.0, -2.518025e-13, 0.0, 1.229363e-16, 0.0, 7.790074e-21, 0.0, 1.234944e-22, 0.0, 2.426206e-26, 0.0, -4.054337e-29, 0.0, 6.07988e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-151.216, 7.5, 1.50919),  # 1
    (153.293, 15.72, None),
    (108.025, 3.9, 1.83481),
    (42.921, 19.9, None),
    (168.868, 3.22, 1.83481),  # 5
    (39.852, 21.49, None),
    (-67.489, 2.83, 1.497),
    (126.699, 31.9, None),
    (343.987, 9.93, 1.883),
    (-116.697, 0.1, None),  # 10
    (140.347, 8.59, 1.883),
    (3508.367, 66.83, None),
    (102.056, 9.46, 1.618),
    (-64.597, 7.44, None),
    (-46.48, 2.0, 1.738),  # 15
    (159.924, 3.9, None),
    (-121.775, 2.07, 1.86966),
    (168.975, 2.97, None),
    (348.285, 15.02, 1.497),
    (-49.724, 4.8, None),  # 20
    (322.067, 13.16, 1.437),
    (-71.04, 1.0, None),
    (-184.194, 6.0, 1.437),
    (-96.985, 0.76, None),
    (4032.64, 8.09, 1.58699),  # 25
    (-119.835, 164.62, None),
    (0.0, 13.3, 1.83481),
    (-136.631, 36.31, None),
    (-174.092, 7.61, 1.738),
    (147.396, 9.28, None),  # 30
    (-456.45, 10.97, 1.83481),
    (-93.496, 59.77, None),
    (-115.396, 9.34, 1.437),
    (-76.118, 113.25, None),
    (0.0, 28.94, None),  # 35
    (-2435.763, 4.33, 1.48749),
    (-222.318, 11.94, None),
    (132.168, 11.25, 1.437),
    (-80.428, 4.16, None),
    (-72.753, 2.01, 1.738),  # 40
    (746.257, 7.81, None),
    (57.145, 11.75, 1.437),
    (-364.451, 0.46, None),
    (-282.772, 4.79, 1.738),
    (69.14, 11.37, None),  # 45
    (526.612, 7.75, 1.437),
    (-139.459, 10.85, None),
    (205.826, 4.11, 1.86966),
    (1005.913, 15.95, None),
    (-508.165, 6.8, 1.86966),  # 50
    (-115.32, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 33.98, None),  # 53
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
