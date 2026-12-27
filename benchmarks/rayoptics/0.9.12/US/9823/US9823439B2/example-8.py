"""US9823439B2/example-8: miniature camera lens, 5 elements, 4.008 mm, f/2.09. RayOptics 0.9.12.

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
EPD = 4.008 / 2.09
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.307, None),  # 1: stop
    (1.456, 0.601, (1.5438, 55.57)),
    (6.812, 0.048, None),
    (14.147, 0.235, (1.6391, 23.25)),
    (3.912, 0.409, None),  # 5
    (-45.331, 0.311, (1.5348, 55.66)),
    (-17.673, 0.574, None),
    (65.75, 0.646, (1.5438, 55.57)),
    (-2.26, 0.077, None),
    (5.89, 0.581, (1.5348, 55.66)),  # 10
    (1.174, 0.5, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.231, 4.261e-02, 3.884e-02, -8.635e-02, 8.711e-02, -4.133e-02, -2.312e-02, 0.0),
    3: (0.0, -2.261e-01, 8.193e-02, 6.852e-01, -1.462e+00, 1.177e+00, -4.011e-01, 3.044e-02),
    4: (0.0, -2.641e-01, 3.966e-01, 3.687e-01, -1.308e+00, 1.161e+00, -2.777e-01, -6.036e-02),
    5: (-7.719, -4.622e-02, 3.997e-01, -8.49e-01, 2.852e+00, -6.002e+00, 6.42e+00, -2.604e+00),
    6: (0.0, -2.387e-01, 1.647e-01, -1.077e+00, 3.646e+00, -6.366e+00, 5.553e+00, -1.805e+00),
    7: (0.0, -1.995e-01, 8.611e-02, -5.096e-01, 1.354e+00, -1.788e+00, 1.2e+00, -3.034e-01),
    8: (-99.0, 1.325e-01, -1.836e-01, 6.895e-02, 6.501e-03, -2.234e-02, 8.963e-03, -1.082e-03),
    9: (-7.703, 3.234e-01, -3.341e-01, 1.835e-01, -6.512e-02, 1.433e-02, -1.732e-03, 8.641e-05),
    10: (0.0, -7.733e-02, -4.928e-02, 4.321e-02, -1.258e-02, 1.807e-03, -1.275e-04, 3.435e-06),
    11: (-6.449, -8.862e-02, 3.034e-02, -9.764e-03, 2.056e-03, -2.335e-04, 1.158e-05, -9.661e-08),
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
