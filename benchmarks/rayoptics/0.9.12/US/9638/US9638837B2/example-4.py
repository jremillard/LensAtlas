"""US9638837B2/example-4: miniature camera lens, 5 elements, 2.96 mm, f/2.47. RayOptics 0.9.12.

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
EPD = 2.96 / 2.47
HALF_FIELD = 37.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.127, 0.371, (1.544, 55.57)),
    (-8.495, 0.024, None),
    (11.125, 0.23, (1.635, 23.97)),
    (1.469, 0.201, None),  # 5
    (7.08, 0.309, (1.544, 55.57)),
    (-5.825, 0.324, None),
    (-1.735, 0.316, (1.544, 55.57)),
    (-2.06, 0.211, None),
    (1.561, 0.54, (1.535, 56.16)),  # 10
    (1.017, 0.18, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.517, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.894, 1.501e-01, -1.209e-01, 5.423e-01, -1.799e+00, 7.787e-01, 0.0, 0.0),
    3: (0.0, 3.529e-01, -8.35e-01, -1.405e-01, 1.269e+00, -1.314e+00, 0.0, 0.0),
    4: (-94.17, 2.921e-01, -3.588e-01, -9.356e-01, 1.54e+00, 1.432e+00, -1.435e+00, 0.0),
    5: (0.0, -8.868e-03, 5.718e-01, -9.592e-01, 9.606e-01, 1.948e-01, -4.217e-01, 0.0),
    6: (72.0, -2.101e-01, 2.834e-01, 2.162e-01, 8.466e-01, -1.489e+00, 6.432e-01, 0.0),
    7: (50.51, -1.949e-01, 1.059e-01, 1.976e-01, -4.079e-01, 7.447e-01, 1.38e+00, 0.0),
    8: (-0.3949, 1.581e-01, -7.94e-01, 6.423e-01, -3.926e-01, -2.717e-01, 1.151e-01, -5.366e-01),
    9: (1.131, 3.46e-02, 1.066e-01, -1.839e-01, 3.955e-02, 2.668e-02, 1.482e-02, -2.354e-02),
    10: (-20.14, -2.564e-01, 1.139e-01, -9.099e-03, -7.088e-03, -2.805e-03, 2.194e-04, 4.311e-04),
    11: (-6.199, -1.603e-01, 8.129e-02, -3.247e-02, 5.892e-03, -2.741e-05, -1.314e-04, 2.717e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
