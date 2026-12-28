"""US10761296B2/example-1: miniature camera lens, 4 elements, 4.3 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 4.3 / 2.8
HALF_FIELD = 37.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (-5.9456, 0.6355, (1.544, 55.57)),
    (-1.9325, 0.7677, None),
    (-10.0578, 0.5982, (1.65, 21.54)),
    (7.5808, 0.1471, None),  # 5
    (-5.7428, 2.5942, (1.535, 55.66)),
    (-1.4113, 0.05, None),
    (2.162, 0.7895, (1.65, 21.54)),
    (1.1077, 1.3, None),
    (0.0, 0.665, (1.517, 64.17)),  # 10
    (0.0, 0.6273, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -7.425817e-02, -6.151775e-02, -3.902822e-02, 3.493176e-01, -7.208485e-01, 4.370831e-01),
    3: (0.03973568, -6.541126e-02, -6.988512e-03, 1.208546e-03, 2.589828e-03, -2.811625e-02, 1.448336e-02),
    4: (0.0, -1.234928e-01, 3.617031e-02, 4.814081e-04, -4.439204e-04, -1.267462e-03, 3.280395e-04),
    5: (5.534241, -7.81703e-02, 2.680906e-02, -6.571213e-03, 1.915016e-03, -4.090292e-04, 2.632294e-05),
    6: (0.0, 4.301271e-02, -2.677901e-02, 1.110481e-02, -2.317089e-03, 2.334286e-04, -1.303587e-05),
    7: (-0.917234, 4.351251e-02, -1.240947e-02, 2.186816e-03, -1.719243e-04, -1.061003e-05, 1.837264e-06),
    8: (-6.75115, -1.75795e-03, -5.110627e-03, 9.83867e-04, -7.849622e-05, -9.250147e-07, 1.311922e-07),
    9: (-3.36705, -1.883674e-02, 1.65048e-03, -1.167193e-05, -1.49983e-05, 9.968423e-07, -1.327252e-08),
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
