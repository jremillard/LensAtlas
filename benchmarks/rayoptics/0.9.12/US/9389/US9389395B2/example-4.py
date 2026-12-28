"""US9389395B2/example-4: miniature camera lens, 4 elements, 2.68 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 2.68 / 2.3
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (1.856, 0.702, (1.5438, 55.57)),
    (-2.564, 0.016, None),
    (5.695, 0.19, (1.6349, 23.97)),
    (1.557, 0.473, None),  # 5
    (-2.612, 0.684, (1.5348, 55.66)),
    (-0.644, 0.043, None),
    (2.082, 0.353, (1.5348, 55.66)),
    (0.543, 0.33, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.652, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.376e-02, -3.38e-02, -1.207e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.579e-01, 4.799e-01, -5.332e-01, -8.536e-03, 0.0, 0.0, 0.0),
    4: (0.0, -3.448e-01, 8.347e-01, -5.726e-01, 2.112e-02, 0.0, 0.0, 0.0),
    5: (0.0, -2.117e-01, 2.76e-01, 2.162e-02, -1.253e-01, 0.0, 0.0, 0.0),
    6: (0.0, 1.673e-01, -3.012e-01, 3.276e-01, -1.236e-01, 0.0, 0.0, 0.0),
    7: (-4.308, -1.851e-01, 2.02e-01, -3.056e-01, 3.281e-01, -1.092e-01, 0.0, 0.0),
    8: (0.0, -3.048e-01, 4.931e-02, 2.808e-02, 6.462e-03, -1.768e-02, 6.816e-03, -8.452e-04),
    9: (-4.558, -1.368e-01, 4.998e-02, -9.423e-03, -2.415e-03, 1.933e-03, -4.712e-04, 4.178e-05),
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
