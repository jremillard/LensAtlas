"""US9678306B2/example-4: miniature camera lens, 5 elements, 2.92 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 2.92 / 2.4
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.091, None),  # 1: stop
    (1.638, 0.349, (1.544, 55.57)),
    (3.535, 0.092, None),
    (2.546, 0.345, (1.544, 55.57)),
    (-19.086, 0.061, None),  # 5
    (-3.423, 0.246, (1.614, 25.58)),
    (8.564, 0.219, None),
    (0.0, 0.263, (1.544, 55.57)),
    (0.0, 0.1, None),
    (-11.981, 0.409, (1.544, 55.57)),  # 10
    (-0.97, 0.234, None),
    (15.3667, 0.427, (1.535, 56.16)),
    (0.9209, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.543, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.07, 3.185e-01, -8.798e-01, 1.714e+00, -2.691e+00, 9.089e-01, -1.764e-01),
    3: (0.0, -2.337e-01, -2.887e-01, -1.081e+00, 3.861e+00, -8.083e+00, 6.222e+00),
    4: (0.0, -1.468e-01, -4.634e-01, 1.231e+00, -9.378e+00, 1.967e+01, -1.542e+01),
    5: (0.0, -1.743e-01, 1.148e-02, 5.754e-01, -4.484e+00, 6.212e+00, -2.875e+00),
    6: (-4.078, -3.297e-01, 9.842e-02, 1.953e+00, -4.711e+00, 3.458e+00, 0.0),
    7: (96.77, -1.302e-01, -9.001e-02, 6.292e-01, -7.27e-01, 2.629e-01, 0.0),
    8: (0.0, -1.155e-01, 1.429e-01, -1.123e+00, 2.621e+00, -2.59e+00, 9.429e-01),
    9: (0.0, -2.681e-01, 5.027e-02, -3.726e-03, 7.303e-02, 0.0, 0.0),
    10: (-350.6, -6.971e-02, -7.057e-03, 2.317e-02, -1.584e-02, 0.0, 0.0),
    11: (-5.607, -1.505e-01, 5.047e-01, -7.642e-01, 6.239e-01, -2.254e-01, 2.247e-02),
    12: (0.0, -2.152e-01, -3.259e-02, 4.832e-02, 2.043e-03, 6.402e-03, -4.864e-03),
    13: (-4.981, -1.917e-01, 1.162e-01, -5.59e-02, 1.654e-02, -2.586e-03, 1.5e-04),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
