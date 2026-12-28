"""US9575288B2/example-3: miniature camera lens, 5 elements, 2.87 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 2.87 / 2.43
HALF_FIELD = 38.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.217, 0.398, (1.544, 55.57)),
    (-11.026, 0.025, None),
    (18.803, 0.23, (1.635, 23.97)),
    (1.895, 0.244, None),  # 5
    (4.579, 0.268, (1.544, 55.57)),
    (5.612, 0.318, None),
    (-13.652, 0.366, (1.544, 55.57)),
    (-1.186, 0.303, None),
    (-32.328, 0.319, (1.535, 56.16)),  # 10
    (1.08, 0.13, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.538, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.363e-02, -1.964e-01, 5.783e-01, -1.515e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.721e-01, -3.654e-01, -9.929e-01, 9.838e-01, 0.0, 0.0, 0.0),
    4: (0.0, 1.735e-01, 2.194e-01, -2.366e+00, 3.204e+00, 0.0, 0.0, 0.0),
    5: (4.884, -7.584e-02, 3.681e-01, -8.029e-01, 4.585e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.923e-01, 1.87e-01, 3.952e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.115e-01, 2.024e-01, -4.073e-01, 8.494e-01, -4.706e-02, 0.0, 0.0),
    8: (0.0, 1.3e-01, -2.502e-01, -2.81e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.676, -1.524e-03, 3.748e-01, -6.173e-01, 3.694e-01, -8.437e-02, 0.0, 0.0),
    10: (-69.83, -3.372e-01, 2.256e-01, -6.736e-02, 8.398e-03, 0.0, 0.0, 0.0),
    11: (-7.567, -2.223e-01, 1.509e-01, -7.816e-02, 2.248e-02, -3.383e-03, 1.381e-04, 2.075e-05),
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
