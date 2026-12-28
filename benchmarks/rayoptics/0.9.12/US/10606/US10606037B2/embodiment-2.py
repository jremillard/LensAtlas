"""US10606037B2/embodiment-2: miniature camera lens, 6 elements, 4.173 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.173 / 2.2
HALF_FIELD = 43.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.19, None),  # 1: stop
    (1.896, 0.456, (1.5449, 55.93)),
    (7.524, 0.04, None),
    (4.802, 0.215, (1.6613, 20.37)),
    (3.6, 0.455, None),  # 5
    (-4.591, 0.3, (1.9591, 17.47)),
    (-10.686, 0.098, None),
    (7.244, 0.406, (1.7725, 49.6)),
    (-44.975, 0.694, None),
    (14.022, 0.646, (1.5352, 56.09)),  # 10
    (-2.222, 0.816, None),
    (-1.601, 0.25, (1.5352, 56.09)),
    (6.657, 0.145, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.065862, 9.906e-04, -1.0355e-02, -7.6358e-03, -6.9564e-04, -1.0497e-02, 3.3019e-03, -7.6442e-05),
    3: (10.605, -6.0633e-02, 7.5447e-03, 3.0626e-02, -3.0573e-02, -3.0364e-03, 7.7042e-03, -2.4612e-03),
    4: (-22.209, -2.2173e-02, 3.7699e-02, 2.3893e-02, 1.0189e-02, -4.9357e-03, -2.5278e-03, 1.1451e-03),
    5: (0.0, -3.1085e-03, -1.6264e-02, 1.3805e-01, -1.9888e-01, 1.4269e-01, -1.6025e-02, -1.1773e-02),
    6: (15.554, -3.0054e-02, -9.0328e-03, 2.1516e-02, -1.1509e-02, -1.0593e-02, 7.1971e-03, 1.0333e-02),
    7: (63.887, -5.9723e-02, 3.7303e-02, 2.1108e-03, -9.8744e-03, 5.6552e-03, -2.2772e-03, 1.5108e-03),
    8: (9.2767, -9.5012e-02, 4.1773e-02, -3.0815e-03, -1.2884e-03, 2.3057e-04, 1.2954e-04, -2.298e-05),
    9: (0.0, -6.2224e-02, 5.5788e-03, -1.9574e-04, 2.2924e-03, -4.1713e-04, 2.2046e-04, -2.9858e-05),
    10: (-19.146, -3.1129e-02, 6.8518e-03, -4.0992e-03, 4.3015e-04, 4.7722e-06, 2.3542e-06, 3.1515e-07),
    11: (-0.35416, 2.4911e-02, 4.4418e-03, -1.9258e-03, 3.9476e-04, -1.6086e-05, -1.768e-06, -8.425e-08),
    12: (-3.2956, -4.0118e-02, 7.4181e-03, 1.2037e-04, -5.5701e-05, -5.2337e-06, 1.1661e-06, -6.0549e-08),
    13: (3.4659, -2.9344e-02, 2.9072e-03, -2.3082e-04, 8.8225e-06, -4.5823e-06, 7.5879e-07, -3.9474e-08),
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
