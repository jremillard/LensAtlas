"""US11314056B2/embodiment-2: miniature camera lens, 6 elements, 3.7 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 3.7 / 1.87
HALF_FIELD = 39.61

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.485, 0.59, (1.5462, 55.95)),
    (3.78, 0.07, None),
    (2.949, 0.228, (1.6682, 20.4)),
    (2.481, 0.338, None),  # 5
    (22.664, 0.329, (1.5462, 55.95)),
    (22.548, 0.123, None),
    (27.581, 0.281, (1.6682, 20.4)),
    (10.99, 0.264, None),
    (14.374, 0.516, (1.5462, 55.95)),  # 10
    (-1.832, 0.297, None),
    (-8.13, 0.677, (1.5142, 56.26)),
    (1.496, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.274, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0214, -7.433443e-03, 4.7021701e-02, -1.37561829e-01, 2.7429502e-01, -3.31729012e-01, 2.19090606e-01, -6.310275e-02),
    3: (-12.1, -2.23474598e-01, 4.27355696e-01, -4.83082967e-01, 3.32605043e-01, -1.39700863e-01, 5.2518332e-02, -2.4483924e-02),
    4: (-3.77, -3.36255268e-01, 5.58694826e-01, -4.18065871e-01, 4.1407308e-02, 1.9246554e-01, -8.5297334e-02, -1.4057738e-02),
    5: (-0.315, -1.87200817e-01, 4.37466701e-01, -7.74684002e-01, 1.545519618e+00, -2.181344516e+00, 1.756334179e+00, -5.42122292e-01),
    6: (-1130.0, -1.16260677e-01, -6.5561534e-02, 2.73428086e-01, -9.47356895e-01, 1.489634754e+00, -1.255407633e+00, 4.6077309e-01),
    7: (-1010000.0, -2.41577768e-01, -2.29817658e-01, 1.19522481e+00, -2.446482698e+00, 2.440640555e+00, -1.199097161e+00, 2.16160933e-01),
    8: (-5550000.0, -4.5037675e-01, 1.26469428e-01, 1.52353075e-01, 5.38176469e-01, -1.900451081e+00, 1.8554115e+00, -6.16497945e-01),
    9: (16.3, -3.27907633e-01, 2.6511109e-02, 3.44828656e-01, -4.08809173e-01, 1.84177568e-01, -2.9468518e-02, 3.477437e-03),
    10: (91.1, -1.30704e-02, -1.50405617e-01, -5.9835343e-02, 3.33360148e-01, -3.32050108e-01, 1.40172481e-01, -2.1610741e-02),
    11: (-4.05, -1.8111425e-02, -2.1023115e-02, -9.5992201e-02, 1.49718293e-01, -7.719212e-02, 1.7425018e-02, -1.471183e-03),
    12: (13.8, -3.04383567e-01, 1.34825139e-01, 3.482849e-03, -1.515516e-02, 4.14445e-03, -4.73552e-04, 2.06322e-05),
    13: (-4.68, -1.8261824e-01, 1.17618934e-01, -5.0436094e-02, 1.3975323e-02, -2.432918e-03, 2.37314e-04, -9.79916e-06),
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
