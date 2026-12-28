"""US11262533B2/embodiment-3: miniature camera lens, 6 elements, 3.691 mm, f/1.69. RayOptics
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
EPD = 3.691 / 1.69
HALF_FIELD = 39.625

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.386, None),  # 1: stop
    (1.672, 0.524, (1.5467, 55.82)),
    (2.61, 0.084, None),
    (3.457, 0.23, (1.6686, 20.53)),
    (3.169, 0.227, None),  # 5
    (5.011, 0.501, (1.5467, 55.82)),
    (-12.362, 0.243, None),
    (-10.048, 0.411, (1.6422, 23.83)),
    (30.965, 0.254, None),
    (7.386, 0.73, (1.5467, 55.82)),  # 10
    (-1.308, 0.278, None),
    (-3.629, 0.3, (1.5375, 56.12)),
    (1.27, 0.47, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.25151, 1.7388e-02, -1.216e-01, 6.4076e-01, -1.9153e+00, 3.5568e+00, -4.1646e+00, 2.9852e+00, -1.1961e+00, 2.0438e-01),
    3: (-4.9924, -8.972e-02, 5.8925e-02, 2.2049e-01, -1.6937e+00, 4.9439e+00, -8.2357e+00, 7.9962e+00, -4.1884e+00, 9.1742e-01),
    4: (0.76966, -2.2257e-01, 1.4896e-01, 2.0638e-01, -1.5202e+00, 4.4271e+00, -7.5339e+00, 7.5435e+00, -4.088e+00, 9.2763e-01),
    5: (3.4592, -1.7203e-01, 9.3665e-02, 3.9852e-01, -1.9434e+00, 5.1602e+00, -8.573e+00, 8.6864e+00, -4.8799e+00, 1.1604e+00),
    6: (-79.294, -3.2685e-02, -1.0716e-01, 1.1453e-01, -4.8032e-01, 1.3657e+00, -2.5129e+00, 2.5819e+00, -1.3447e+00, 2.6325e-01),
    7: (69.463, -1.3824e-01, -7.5217e-02, 2.5859e-01, -9.1385e-01, 1.849e+00, -2.2083e+00, 1.564e+00, -6.0779e-01, 9.7684e-02),
    8: (41.317, -1.9674e-01, 1.0433e-01, -3.0808e-01, 9.244e-01, -1.6775e+00, 2.0868e+00, -1.6291e+00, 6.9902e-01, -1.2623e-01),
    9: (-87.874, -1.5525e-01, 7.2765e-02, -5.2124e-02, 1.1423e-01, -1.1277e-01, 5.0354e-02, -5.5778e-03, -3.1698e-03, 8.522e-04),
    10: (15.533, -3.1485e-02, 1.8874e-02, -1.2549e-01, 2.5476e-01, -2.5051e-01, 1.4112e-01, -4.7272e-02, 8.7273e-03, -6.7797e-04),
    11: (-7.6356, -4.9561e-02, 8.6339e-02, -1.4335e-01, 1.4434e-01, -6.9658e-02, 1.3947e-02, 2.2988e-04, -4.8053e-04, 4.9547e-05),
    12: (-0.46296, -7.7509e-02, -1.7171e-01, 2.7876e-01, -1.9742e-01, 8.082e-02, -1.914e-02, 2.4319e-03, -1.3408e-04, 1.1034e-06),
    13: (-6.3761, -1.4275e-01, 8.8988e-02, -3.7191e-02, 9.9261e-03, -1.5589e-03, 8.1532e-05, 1.5788e-05, -3.014e-06, 1.5818e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
