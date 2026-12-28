"""US10444472B2/embodiment-2: miniature camera lens, 7 elements, 3.866 mm, f/2.15. RayOptics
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
EPD = 3.866 / 2.15
HALF_FIELD = 37.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.692, 0.205, (1.6713, 19.24)),
    (1.217, 0.061, None),
    (1.906, 0.584, (1.7725, 49.46)),
    (10.349, 0.157, None),  # 5
    (-2464.695, 0.41, (1.5346, 56.07)),
    (-8.125, 0.692, None),
    (-5.709, 0.28, (1.6613, 20.37)),
    (139.61, 0.195, None),
    (-5.203, 0.573, (1.7725, 49.46)),  # 10
    (-1.266, 0.03, None),
    (-8.758, 0.416, (1.5346, 56.07)),
    (3.495, 0.03, None),
    (2.404, 0.3, (1.5352, 56.12)),
    (1.166, 0.61, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.306, -4.0708e-02, 4.2742e-02, -4.3729e-02, -2.9456e-02, 6.1965e-02, -2.4875e-02, 9.1326e-04),
    3: (-4.5414, -6.0467e-03, -2.6436e-02, 2.5735e-02, -1.1461e-02, -1.5174e-02, 2.5774e-02, -7.7889e-03),
    4: (-0.82312, -6.7115e-02, 5.2284e-02, -1.0347e-02, 1.0338e-03, 4.7356e-03, -2.1381e-03, -9.6001e-04),
    5: (0.0, -2.5627e-02, 2.2966e-02, -2.599e-02, 1.5179e-02, 3.0519e-04, -3.5291e-04, -3.9822e-03),
    6: (0.0, -1.5368e-02, -2.5703e-02, 8.9018e-03, -2.3538e-02, 2.1402e-03, 1.0067e-04, 2.4977e-03),
    7: (10.173, -1.1874e-02, -1.8139e-02, -1.1301e-02, -1.3591e-03, -2.8441e-03, -4.4814e-04, 2.8261e-03),
    8: (0.0, -1.1925e-01, 3.3675e-03, -7.0608e-03, 7.9517e-03, -9.2953e-03, -2.1034e-03, 1.4109e-03),
    9: (0.0, -1.081e-01, 2.0498e-02, -5.8235e-04, -3.0705e-04, -7.7087e-04, 8.0627e-05, 1.7247e-04),
    10: (5.8916, -2.6237e-03, 1.8955e-02, -2.5404e-03, -3.6387e-04, -4.822e-04, 3.4487e-04, -3.8033e-05),
    11: (-4.4009, -4.755e-02, 3.635e-02, -3.6163e-03, -7.4391e-04, -1.011e-04, 9.0331e-05, 8.3437e-06),
    12: (0.0, -2.2818e-02, 2.4974e-03, -7.1036e-04, 9.861e-06, -5.298e-06, 2.2342e-05, 6.7042e-07),
    13: (-22.033, -1.8244e-02, -4.6021e-03, 6.4137e-04, 1.568e-05, 2.5079e-06, -1.4887e-06, 2.4105e-07),
    14: (-5.1554, -3.5593e-02, 8.1457e-04, 3.1553e-04, 1.7894e-05, 2.5383e-07, -6.106e-07, 1.2358e-08),
    15: (-5.438, -3.2337e-02, 4.9549e-03, -4.0846e-04, 7.0492e-06, 6.6311e-07, -1.5294e-08, -1.0343e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
