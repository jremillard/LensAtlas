"""US9575288B2/example-4: miniature camera lens, 5 elements, 2.92 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 2.92 / 2.24
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.197, 0.401, (1.535, 56.16)),
    (-8.46, 0.027, None),
    (28.428, 0.23, (1.614, 25.58)),
    (1.813, 0.252, None),  # 5
    (4.921, 0.292, (1.535, 56.16)),
    (6.139, 0.294, None),
    (-15.081, 0.369, (1.535, 56.16)),
    (-1.16, 0.298, None),
    (-11.05, 0.309, (1.535, 56.16)),  # 10
    (1.13, 0.13, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.561, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.01087, -2.336e-02, -1.97e-01, 5.61e-01, -1.568e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.745e-01, -3.588e-01, -9.834e-01, 1.128e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.776e-01, 2.419e-01, -2.299e+00, 3.23e+00, 0.0, 0.0, 0.0),
    5: (4.75, -7.572e-02, 3.921e-01, -7.178e-01, 2.812e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.828e-01, 2.024e-01, 4.072e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.166e-01, 1.897e-01, -4.113e-01, 8.384e-01, -1.303e-01, 0.0, 0.0),
    8: (0.0, 1.127e-01, -2.63e-01, -2.28e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.333, -1.413e-03, 3.753e-01, -6.175e-01, 3.697e-01, -8.292e-02, 0.0, 0.0),
    10: (-89.29, -3.356e-01, 2.263e-01, -6.704e-02, 8.518e-03, 0.0, 0.0, 0.0),
    11: (-8.539, -2.221e-01, 1.508e-01, -7.817e-02, 2.247e-02, -3.382e-03, 1.395e-04, 2.177e-05),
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
