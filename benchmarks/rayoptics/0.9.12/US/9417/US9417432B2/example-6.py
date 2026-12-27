"""US9417432B2/example-6: miniature camera lens, 5 elements, 4.564 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.564 / 2.04
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.985, 0.656, (1.5438, 55.57)),
    (-44.041, 0.071, None),
    (4.656, 0.2, (1.6349, 23.97)),
    (1.9, 0.545, None),  # 5
    (17.604, 0.789, (1.5346, 56.16)),
    (-12.132, 0.584, None),
    (100.0, 0.525, (1.5348, 55.66)),
    (-2.328, 0.605, None),
    (-12.184, 0.5, (1.5348, 55.66)),  # 10
    (1.786, 0.32, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.549, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 9.328e-03, -8.81e-03, 1.682e-02, -8.126e-03, 2.096e-03, 0.0, 0.0),
    3: (0.0, 1.345e-02, 2.967e-02, -2.014e-02, -1.478e-03, 1.406e-03, 0.0, 0.0),
    4: (0.0, -1.082e-01, 1.624e-01, -1.366e-01, 4.25e-02, -5.303e-03, 0.0, 0.0),
    5: (0.0, -1.233e-01, 1.586e-01, -1.138e-01, 3.296e-02, -2.819e-05, 0.0, 0.0),
    6: (0.0, -4.5e-02, 2.751e-02, -2.136e-02, 1.261e-02, -2.167e-03, 0.0, 0.0),
    7: (0.0, -3.71e-02, -2.382e-02, 2.114e-02, -9.663e-03, 2.083e-03, 0.0, 0.0),
    8: (0.0, 3.656e-02, -3.679e-02, 1.176e-02, -2.875e-03, 3.193e-04, 0.0, 0.0),
    9: (-5.05, 5.38e-02, -3.186e-02, 9.143e-03, -1.15e-03, 4.356e-05, 1.088e-06, 0.0),
    10: (0.0, -8.915e-02, 7.584e-03, 7.44e-03, -2.312e-03, 2.966e-04, -1.843e-05, 4.563e-07),
    11: (-6.142, -6.515e-02, 2.05e-02, -4.684e-03, 7.389e-04, -7.743e-05, 4.67e-06, -1.18e-07),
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
