"""US8773771B2/example-6: miniature camera lens, 4 elements, 3.57 mm, f/2.7. RayOptics 0.9.12.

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
EPD = 3.57 / 2.7
HALF_FIELD = 38.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (2.752, 0.95, (1.53368, 55.9)),
    (-1.808, 0.06, None),
    (-4.208, 0.51, (1.58366, 30.31)),
    (2.559, 0.55, None),  # 5
    (-5.127, 0.89, (1.53368, 55.9)),
    (-0.78, 0.14, None),
    (-10.103, 0.52, (1.53368, 55.9)),
    (0.979, 0.85, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.505, -4.16755e-02, -1.42717e-02, -5.03376e-02, 1.22474e-02, -6.52524e-04, 0.0, 0.0),
    3: (-11.096, -1.85216e-01, 1.16308e-01, -4.70315e-02, -7.85153e-03, -8.65167e-03, 0.0, 0.0),
    4: (-65.155, -1.29531e-01, 5.12818e-02, 4.4438e-02, -1.66526e-02, -1.77233e-04, 0.0, 0.0),
    5: (-11.722, 2.88106e-02, -2.41356e-02, 8.13664e-03, 3.281e-03, -8.76236e-04, 0.0, 0.0),
    6: (-2.733, -6.89399e-02, 1.12794e-01, -5.92483e-02, 9.29311e-03, 1.72055e-04, 7.04992e-05, -2.95654e-04),
    7: (-3.238, -1.51732e-01, 1.09416e-01, -2.25464e-02, 1.76828e-03, 6.25721e-05, 9.00277e-06, 1.01901e-05),
    9: (-6.828, -3.78831e-02, 6.92859e-03, -1.10287e-03, 5.32732e-05, -4.40645e-07, -1.51789e-08, -3.81205e-08),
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
