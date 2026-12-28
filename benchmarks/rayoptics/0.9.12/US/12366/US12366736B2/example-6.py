"""US12366736B2/example-6: wide-angle lens, 6 elements, 1.76 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.76 / 2.2
HALF_FIELD = 60.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.0687, 0.3772, (1.535, 55.69)),  # 1
    (1.624, 0.635, None),
    (2.652, 0.8534, (1.614, 25.59)),
    (4.5408, 0.0398, None),
    (0.0, 0.0022, None),  # 5: stop
    (2.3411, 0.6086, (1.544, 55.93)),
    (-2.08, 0.1818, None),
    (-10.2555, 0.3227, (1.671, 19.24)),
    (5.5701, 0.1633, None),
    (-35.4204, 0.8887, (1.535, 55.69)),  # 10
    (-0.8246, 0.0272, None),
    (1.9282, 0.4521, (1.639, 23.52)),
    (0.7544, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6386, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.858126e-01, -3.218308e-01, 2.880475e-01, -1.906151e-01, 8.894571e-02, -2.818636e-02, 5.730363e-03, -6.711933e-04, 3.440781e-05),
    2: (-0.7833034, 4.095902e-01, -7.766193e-02, -1.143245e+00, 4.139259e+00, -8.090557e+00, 9.933397e+00, -7.623109e+00, 3.246575e+00, -5.725344e-01),
    3: (-3.282657, 6.978692e-03, -2.330012e-01, 9.528692e-01, -3.078609e+00, 6.310068e+00, -8.241498e+00, 6.533959e+00, -2.805588e+00, 4.951238e-01),
    4: (9.71079, -2.166739e-01, 7.288332e-01, -1.17932e+01, 1.58486e+02, -1.180113e+03, 5.124015e+03, -1.290979e+04, 1.747929e+04, -9.788889e+03),
    6: (0.0, -3.872278e-01, 3.536369e+00, -5.319339e+01, 5.027119e+02, -2.993887e+03, 1.11164e+04, -2.486072e+04, 3.03773e+04, -1.543428e+04),
    7: (5.74654, -3.052922e-01, -8.488803e-02, 2.679508e+00, -2.112099e+01, 9.705363e+01, -2.77677e+02, 4.79414e+02, -4.557199e+02, 1.808511e+02),
    8: (0.0, -6.01104e-01, 1.085463e+00, -7.817767e+00, 4.305321e+01, -1.429041e+02, 2.965559e+02, -3.762232e+02, 2.652387e+02, -7.925426e+01),
    9: (0.0, -2.823241e-01, 3.867642e-01, -1.143398e+00, 3.932761e+00, -8.013709e+00, 1.010668e+01, -7.83408e+00, 3.395722e+00, -6.426072e-01),
    10: (0.0, 4.924658e-02, 1.060645e-01, -9.384482e-01, 2.445091e+00, -3.572138e+00, 3.140153e+00, -1.641887e+00, 4.710767e-01, -5.713448e-02),
    11: (-4.499806, -1.198078e-01, 2.141299e-01, -1.877875e-01, -1.661284e-02, 2.282701e-01, -2.530719e-01, 1.290314e-01, -3.157182e-02, 2.982541e-03),
    12: (-1.591177, -1.533428e-01, 1.122834e-01, -1.505404e-01, 1.383924e-01, -7.636976e-02, 2.464943e-02, -4.563044e-03, 4.497355e-04, -1.833414e-05),
    13: (-5.364008, -2.145495e-02, -2.956238e-02, 2.604406e-02, -1.101096e-02, 2.628842e-03, -3.622735e-04, 2.67596e-05, -8.599348e-07, 5.253936e-09),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
