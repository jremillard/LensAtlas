"""US10451839B2/embodiment-1: miniature camera lens, 6 elements, 4.137 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.137 / 2.2
HALF_FIELD = 42.935

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.836, 0.652, (1.5439, 55.95)),
    (6.274, 0.055, None),
    (6.574, 0.208, (1.7174, 29.52)),
    (3.502, 0.319, None),  # 5
    (-35.4, 0.431, (1.5439, 55.95)),
    (-3.936, 0.348, None),
    (-5.813, 0.159, (1.7174, 29.52)),
    (-7.424, 0.36, None),
    (3.083, 0.426, (1.5352, 56.12)),  # 10
    (-52.834, 0.803, None),
    (-1.31, 0.216, (1.5352, 56.12)),
    (-8.389, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.309, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20295, 1.0844e-02, -3.5075e-03, -5.1225e-03, 1.2164e-02, -6.3072e-03, 2.5049e-03, -8.2974e-03),
    3: (17.721, -1.3694e-01, 1.0926e-01, -2.8209e-02, -3.1582e-02, 9.08e-03, 4.5109e-03, -8.2069e-03),
    4: (21.094, -1.6076e-01, 1.6551e-01, -6.1518e-02, -2.3028e-02, 1.107e-02, 1.1556e-02, -6.8498e-03),
    5: (5.5956, -4.8527e-02, 8.4054e-02, -2.5877e-02, 1.2354e-02, -4.007e-02, 4.0539e-02, -1.1513e-02),
    6: (0.0, -6.0776e-02, 1.1709e-03, 2.0636e-03, -9.2178e-03, 2.5554e-02, -2.9301e-02, 1.3016e-02),
    7: (1.5704, -7.1723e-02, -1.245e-02, 4.7644e-03, 2.2549e-03, -1.4154e-02, 9.2496e-03, -1.2809e-03),
    8: (-35.929, -1.2459e-01, 7.0319e-02, -1.4147e-02, -1.3676e-04, 2.5187e-03, -1.2678e-03, 1.6531e-04),
    9: (-4.3418, -1.2165e-01, 6.0971e-02, -7.8371e-04, -2.0931e-03, -3.263e-04, 1.0995e-04, -2.0394e-06),
    10: (-1.0747, -6.0352e-02, -4.7967e-04, -5.9672e-04, -9.5928e-04, 5.8599e-04, -1.8814e-04, 2.5136e-05),
    11: (-6885.7, 3.1894e-02, -3.2007e-02, 8.9949e-03, -1.5491e-03, 1.7854e-04, -1.5769e-05, 8.8594e-07),
    12: (-1.7105, 2.2115e-02, -1.5698e-02, 5.8181e-03, -9.8991e-04, 8.9761e-05, -4.2075e-06, 8.7549e-08),
    13: (-204.4, 4.649e-03, -8.405e-03, 2.6425e-03, -5.1204e-04, 5.2733e-05, -2.6553e-06, 5.9313e-08),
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
