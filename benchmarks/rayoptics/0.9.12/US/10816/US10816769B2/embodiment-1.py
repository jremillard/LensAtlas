"""US10816769B2/embodiment-1: miniature camera lens, 6 elements, 3.384 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.384 / 2.2
HALF_FIELD = 41.035

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.898, 0.216, (1.671, 19.243)),
    (1.295, 0.086, None),
    (1.933, 0.272, (1.702, 41.239)),
    (4.169, 0.12, None),  # 5
    (2.219, 0.416, (1.545, 55.987)),
    (10.511, 0.4, None),
    (-6.959, 0.374, (1.535, 56.115)),
    (-2.192, 0.466, None),
    (-0.671, 0.231, (1.671, 19.243)),  # 10
    (-0.953, 0.03, None),
    (1.501, 0.964, (1.535, 56.115)),
    (1.427, 0.816, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.9352, -1.4306e-01, 1.7503e-01, -1.534e-01, -3.8392e-02, 1.5877e-01, 2.0301e-01, -3.1816e-01),
    3: (-3.2996, -1.5768e-01, 2.3853e-01, -1.1819e-01, -3.1045e-01, 2.517e-01, 7.6152e-01, -8.0801e-01),
    4: (1.8751, -2.153e-01, 2.0472e-01, -1.1973e-01, -1.0209e-01, 4.641e-03, 2.5139e-02, 1.0791e-01),
    5: (-127.55, 5.1133e-02, -3.562e-02, 1.5495e-01, 1.4136e-01, -3.9342e-01, -5.8198e-01, 9.0468e-01),
    6: (0.88299, -1.4144e-01, 2.3956e-01, -1.763e-01, -6.2123e-02, 9.1346e-03, 1.1316e-01, -1.562e-01),
    7: (-36.915, -1.0018e-01, -2.5983e-02, -1.527e-02, -1.9706e-02, -1.1068e-02, -4.5655e-02, 2.8152e-03),
    8: (8.1079, -1.4976e-01, -4.9791e-02, -3.5295e-03, -2.2545e-02, 7.6111e-02, 8.1199e-02, -5.5383e-02),
    9: (2.7158, -8.3486e-02, 1.5305e-02, 4.2439e-03, 5.0297e-03, 3.5553e-02, 2.979e-02, -1.0186e-02),
    10: (-3.3643, -6.5758e-02, -1.3924e-02, -5.2909e-03, 1.0126e-02, 1.9774e-03, -6.2867e-03, -2.0972e-03),
    11: (-3.1658, -6.1013e-03, -1.4251e-02, 5.0829e-03, 2.1498e-03, 9.7278e-04, 7.1294e-04, 1.37e-05),
    12: (-12.273, -1.1795e-01, 1.5282e-02, 1.1832e-03, 1.3086e-04, 1.4918e-06, -1.5069e-05, 5.2772e-07),
    13: (-4.9078, -5.5464e-02, 1.2874e-02, -2.147e-03, 1.3825e-04, 1.8593e-06, -6.0267e-07, -2.0906e-08),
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
