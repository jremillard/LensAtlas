"""US9417432B2/example-2: miniature camera lens, 5 elements, 4.649 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 4.649 / 2.22
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (1.934, 0.598, (1.5438, 55.57)),
    (-100.0, 0.057, None),
    (6.01, 0.2, (1.6349, 23.97)),
    (2.123, 0.432, None),  # 5
    (15.5, 0.814, (1.5346, 56.16)),
    (-27.268, 0.613, None),
    (-6.725, 0.525, (1.5348, 55.66)),
    (-1.345, 0.333, None),
    (-16.563, 0.584, (1.5348, 55.66)),  # 10
    (1.47, 0.347, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.927, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.365, 8.116e-04, -1.139e-02, 2.055e-03, 6.499e-03, -3.615e-03, -3.282e-03),
    3: (0.0, -1.074e-01, 3.583e-01, -5.847e-01, 5.808e-01, -3.493e-01, 8.928e-02),
    4: (0.0, -2.705e-01, 6.893e-01, -9.808e-01, 8.687e-01, -4.68e-01, 1.148e-01),
    5: (-7.943, -9.656e-02, 3.43e-01, -4.22e-01, 3.137e-01, -1.316e-01, 2.682e-02),
    6: (0.0, -7.059e-02, 5.35e-03, 1.407e-02, -2.185e-02, 1.244e-02, 0.0),
    7: (0.0, -4.105e-02, -2.537e-02, 1.992e-02, -1.187e-02, 3.485e-03, 0.0),
    8: (0.0, 2.419e-02, -3.206e-04, -7.826e-03, 2.437e-03, -2.334e-04, 0.0),
    9: (-2.882, 5.149e-02, -2.906e-02, 1.952e-02, -6.224e-03, 8.984e-04, -4.919e-05),
    10: (0.0, -4.29e-02, -8.955e-03, 8.763e-03, -1.878e-03, 1.733e-04, -6.052e-06),
    11: (-6.712, -4.788e-02, 1.253e-02, -2.566e-03, 3.336e-04, -2.533e-05, 8.437e-07),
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
