"""US11822051B2/table-10: camera lens, 7 elements, 12.8 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 12.8 / 3.4
HALF_FIELD = 14.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.6, (1.6349, 23.9)),  # 1
    (0.0, 2.6, (1.6349, 23.9)),
    (0.0, 2.2825, None),
    (10.56728, 1.5, (1.66, 20.4)),
    (30.59094, 1.6, None),  # 5
    (20.71156, 0.8, (1.5676, 37.3)),
    (3.68714, 0.0, None),
    (0.0, 4.48, None),  # 8: stop
    (4.6546, 1.95, (1.5441, 56)),
    (-15.94063, 0.7587, None),  # 10
    (-23.32517, 1.2, (1.615, 25.9)),
    (5.29307, 0.12, None),
    (4.53396, 1.45, (1.5441, 56)),
    (-37.03922, 3.07531, None),
    (-20.49173, 3.38, (1.6714, 19.2)),  # 15
    (-6.46999, 0.4262, None),
    (-9.63313, 1.0098, (1.5441, 56)),
    (7.5, 2.72, None),
    (0.0, 0.3, (1.5167, 64.1)),
    (0.0, 0.388, None),  # 20
    (0.0, 0.1519, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-11.1709626, 3.329028e-03, -4.72689e-04, 1.47904e-04, -4.4e-05, 1.1e-05, -2.04e-06, 2.43e-07, -1.63e-08, 4.69e-10),
    5: (-99.0, 4.105607e-03, -1.316934e-03, 5.32089e-04, -1.80262e-04, 4.97e-05, -1.05e-05, 1.49e-06, -1.23e-07, 4.43e-09),
    6: (0.0, -1.2465822e-02, -1.290175e-03, 1.808047e-03, -8.13822e-04, 2.45403e-04, -5.27e-05, 7.46e-06, -5.98e-07, 1.95e-08),
    7: (-0.381533001, -1.8081983e-02, 1.2009e-04, 1.738762e-03, -1.083095e-03, 4.49e-04, -1.34636e-04, 2.7e-05, -3.15e-06, 1.59e-07),
    9: (0.176027917, -3.9e-05, -5.75e-05, 1.45668e-04, -5.58e-05, 9.73e-06, -6.56e-07, 2e-08, -4.4e-09, 3.5e-10),
    10: (-4.380728333, -9.17586e-04, 8.41937e-04, 5.17801e-04, -4.31423e-04, 1.23e-04, -1.47e-05, 3.01e-07, 7.39e-08, -4.29e-09),
    11: (-0.00000000265, -1.0734809e-02, 3.777219e-03, 1.073792e-03, -1.63704e-03, 6.88475e-04, -1.42545e-04, 1.47e-05, -6.18e-07, 1.21e-09),
    12: (0.135825238, -2.0815713e-02, 1.679692e-02, -7.995234e-03, 1.905339e-03, -5.74e-06, -8.78e-05, 1.51e-05, -7.72e-07, -2.98e-09),
    13: (0.48452235, -7.922029e-03, 1.5233134e-02, -1.0359651e-02, 4.062044e-03, -8.46346e-04, 7.77e-05, 1.08e-06, -7.37e-07, 3.9e-08),
    14: (-0.00000000114, 9.762195e-03, -1.28e-05, 6.61654e-04, -1.667334e-03, 1.440604e-03, -6.35954e-04, 1.5732e-04, -2.08e-05, 1.13e-06),
    15: (-6.702870961, 4.58486e-03, -2.471294e-03, 2.046521e-03, -1.405064e-03, 5.80435e-04, -1.44539e-04, 2.1e-05, -1.63e-06, 5.21e-08),
    16: (-4.398560658, -1.830474e-03, 1.66915e-04, 8.56762e-04, -6.83273e-04, 2.36929e-04, -4.42e-05, 4.52e-06, -2.37e-07, 4.98e-09),
    17: (3.150690706, -2.499084e-02, 1.0781553e-02, -3.4022e-03, 7.51858e-04, -9.37e-05, 5.39e-06, -5.03e-08, -7.24e-09, 2.13e-10),
    18: (1.77002095, -2.4376318e-02, 1.0434738e-02, -4.28913e-03, 1.385089e-03, -3.03682e-04, 4.27e-05, -3.63e-06, 1.65e-07, -3.06e-09),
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
# From surface 18, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
