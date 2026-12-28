"""US10761296B2/example-3: miniature camera lens, 4 elements, 4.3 mm, f/2.8. RayOptics 0.9.12.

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
    (-6.2678, 0.6522, (1.544, 55.57)),
    (-1.9577, 0.7961, None),
    (-11.4379, 0.5544, (1.65, 21.54)),
    (6.9488, 0.1692, None),  # 5
    (-6.1818, 2.6632, (1.535, 55.66)),
    (-1.4214, 0.05, None),
    (2.1325, 0.7907, (1.65, 21.54)),
    (1.088, 1.3, None),
    (0.0, 0.665, (1.517, 64.17)),  # 10
    (0.0, 0.5314, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -6.8317e-02, -7.239842e-02, -1.575512e-02, 3.588831e-01, -7.808087e-01, 4.867046e-01),
    3: (-0.03568617, -6.44267e-02, -9.360713e-04, -6.523585e-03, 2.742324e-03, -1.904307e-02, 1.033722e-02),
    4: (0.0, -1.213829e-01, 3.690383e-02, -7.947931e-05, -1.751293e-04, -1.124709e-03, 2.439569e-04),
    5: (5.23146, -7.882346e-02, 2.712146e-02, -6.423773e-03, 1.902222e-03, -4.220861e-04, 2.631703e-05),
    6: (0.0, 4.289937e-02, -2.677325e-02, 1.110372e-02, -2.302521e-03, 2.375369e-04, -1.490994e-05),
    7: (-0.921597, 4.353666e-02, -1.235683e-02, 2.186972e-03, -1.711561e-04, -1.038282e-05, 1.913433e-06),
    8: (-6.540795, -1.385346e-03, -5.059885e-03, 9.792584e-04, -7.775692e-05, -9.586614e-07, 1.624207e-07),
    9: (-3.259852, -1.866002e-02, 1.602263e-03, -1.054759e-05, -1.474421e-05, 9.86326e-07, -1.457321e-08),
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
