"""US11262546B2/example-3: miniature camera lens, 7 elements, 4.13 mm, f/1.62. RayOptics 0.9.12.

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
EPD = 4.13 / 1.62
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.42, None),  # 1: stop
    (2.0411, 0.6303, (1.544, 55.57)),
    (6.9838, 0.1699, None),
    (3.4646, 0.2214, (1.671, 19.24)),
    (2.4061, 0.209, None),  # 5
    (0.0, 0.0714, None),
    (6.8264, 0.4751, (1.544, 55.57)),
    (-11.9307, 0.2067, None),
    (-3.3866, 0.2789, (1.661, 20.37)),
    (-6.4826, 0.234, None),  # 10
    (3.5029, 0.3631, (1.544, 55.57)),
    (3.0933, 0.2508, None),
    (2.5962, 0.493, (1.544, 55.57)),
    (-2.664, 0.3776, None),
    (-2.5388, 0.3538, (1.535, 55.66)),  # 15
    (2.0839, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3406, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9421566, 1.133954e-02, 7.120172e-03, -2.226298e-05, -7.763845e-03, 7.048263e-03, -1.993155e-03, 0.0),
    3: (13.07145, -4.835978e-02, 5.169766e-02, -7.240124e-02, 6.073338e-02, -2.536182e-02, 3.852834e-03, 0.0),
    4: (1.34997, -1.054758e-01, 2.074763e-02, -3.762735e-03, 3.279561e-02, -2.82737e-02, 7.586437e-03, 0.0),
    5: (-12.20454, 3.500599e-02, -5.355221e-02, -2.440824e-02, 1.394142e-01, -1.243245e-01, 3.894726e-02, 0.0),
    7: (12.57807, 1.435939e-02, -7.874152e-02, 5.945393e-02, -7.330017e-02, 4.096033e-02, -1.185023e-02, 0.0),
    8: (90.0, 1.327335e-01, -4.774709e-01, 7.809588e-01, -8.33079e-01, 4.426809e-01, -8.975042e-02, 0.0),
    9: (3.763721, 1.657076e-01, -5.660568e-01, 8.655371e-01, -8.940126e-01, 5.385254e-01, -1.579309e-01, 1.689352e-02),
    10: (0.0, -5.531599e-03, -7.079177e-02, -4.62791e-02, 1.25515e-01, -7.246544e-02, 1.216513e-02, 6.340728e-04),
    11: (-23.81136, -1.831977e-01, 2.034785e-01, -1.761024e-01, 1.064189e-02, 7.444478e-02, -4.222662e-02, 6.948176e-03),
    12: (0.6001322, -4.220985e-01, 4.184678e-01, -4.021381e-01, 2.361391e-01, -7.668335e-02, 1.309101e-02, -9.298752e-04),
    13: (0.3874708, -1.428726e-01, 1.344257e-01, -1.323927e-01, 5.117251e-02, -8.501635e-03, 5.34582e-04, -4.362565e-06),
    14: (-36.72511, -2.201591e-03, 1.235323e-01, -1.33796e-01, 5.89252e-02, -1.318767e-02, 1.495967e-03, -6.867073e-05),
    15: (-27.31183, -2.22782e-01, 1.303949e-01, -2.99908e-02, 1.645241e-03, 5.538711e-04, -1.041042e-04, 5.190497e-06),
    16: (-0.4668482, -2.198308e-01, 1.240422e-01, -5.084782e-02, 1.304518e-02, -2.005137e-03, 1.676599e-04, -5.875119e-06),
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
