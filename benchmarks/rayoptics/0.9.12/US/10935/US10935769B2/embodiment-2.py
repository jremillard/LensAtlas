"""US10935769B2/embodiment-2: miniature camera lens, 6 elements, 4.231 mm, f/1.69. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.231 / 1.69
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.555, None),  # 1: stop
    (1.6363, 0.819, (1.53, 62.06)),
    (4.6656, 0.105, None),
    (5.388, 0.248, (1.671, 19.24)),
    (3.8521, 0.31, None),  # 5
    (26.8978, 0.31, (1.544, 56.04)),
    (68.1478, 0.228, None),
    (6.628, 0.341, (1.615, 25.96)),
    (4.1655, 0.332, None),
    (5.6774, 0.646, (1.544, 56.04)),  # 10
    (-1.89, 0.336, None),
    (-2.9549, 0.366, (1.535, 56.11)),
    (1.968, 0.3, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36024, 2.8625e-03, 4.4156e-02, -1.4745e-01, 3.2647e-01, -4.4825e-01, 3.8445e-01, -2.0037e-01, 5.7996e-02, -7.2777e-03),
    3: (9.3076, -7.5233e-02, 7.1185e-03, 8.6716e-03, 2.7685e-02, -1.0917e-01, 1.5727e-01, -1.2754e-01, 5.585e-02, -1.0178e-02),
    4: (15.319, -1.1822e-01, 8.1114e-02, -2.0176e-01, 7.5875e-01, -1.5179e+00, 1.7598e+00, -1.2095e+00, 4.603e-01, -7.4583e-02),
    5: (8.5733, -6.1395e-02, -7.6375e-03, 3.6568e-01, -1.5009e+00, 4.0584e+00, -6.9024e+00, 7.0436e+00, -3.9401e+00, 9.3384e-01),
    6: (-28.986, -5.2505e-02, -1.0864e-02, 1.596e-01, -1.0167e+00, 2.8815e+00, -4.986e+00, 5.2623e+00, -3.1075e+00, 7.8452e-01),
    7: (99.0, -1.1562e-01, 1.0223e-01, 1.3519e-01, -1.2837e+00, 3.2028e+00, -4.4544e+00, 3.6371e+00, -1.6307e+00, 3.1123e-01),
    8: (12.898, -2.9124e-01, 3.5855e-01, -8.0932e-01, 1.7296e+00, -2.7149e+00, 2.7642e+00, -1.7333e+00, 6.1177e-01, -9.3543e-02),
    9: (-21.345, -2.3089e-01, 2.2359e-01, -3.8473e-01, 5.6647e-01, -5.7512e-01, 3.7301e-01, -1.4334e-01, 2.9461e-02, -2.4896e-03),
    10: (-24.85, 1.0617e-02, -7.005e-02, 8.7564e-02, -8.3494e-02, 5.1435e-02, -2.0957e-02, 5.3523e-03, -7.5183e-04, 4.3647e-05),
    11: (-4.9198, 6.4533e-02, -9.0273e-02, 9.4661e-02, -5.5466e-02, 1.8028e-02, -3.3242e-03, 3.3863e-04, -1.7441e-05, 3.7016e-07),
    12: (-0.89422, -1.8172e-01, 1.2042e-01, -5.1361e-02, 2.1603e-02, -7.0198e-03, 1.4618e-03, -1.8209e-04, 1.2424e-05, -3.587e-07),
    13: (-17.71, -1.0189e-01, 5.3766e-02, -2.0023e-02, 4.7208e-03, -6.7875e-04, 4.3821e-05, 1.6541e-06, -3.9742e-07, 1.5489e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
