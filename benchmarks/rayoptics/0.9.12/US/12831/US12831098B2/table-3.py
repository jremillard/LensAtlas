"""US12831098B2/table-3: miniature camera lens, 5 elements, 2.936 mm, f/2.14. RayOptics 0.9.12.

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
EPD = 2.936 / 2.14
HALF_FIELD = 42.735

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (2.869, 0.804, (1.5444, 55.82)),
    (-1.733, 0.039, None),
    (-5.975, 0.222, (1.67, 19.39)),
    (3.628, 0.192, None),  # 5
    (104.852, 0.387, (1.5444, 55.82)),
    (-52.434, 0.198, None),
    (-1.223, 0.492, (1.5444, 55.82)),
    (-1.436, 0.03, None),
    (1.044, 0.877, (1.5346, 55.69)),  # 10
    (0.959, 0.708, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-11.203, 9.6646e-03, 1.8751e-01, -3.4297e+00, 2.8476e+01, -1.4976e+02, 4.8794e+02, -9.533e+02, 1.0202e+03, -4.5914e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-6.4739, 9.4405e-01, -9.2646e+00, 5.473e+01, -2.4405e+02, 7.9757e+02, -1.831e+03, 2.7638e+03, -2.4399e+03, 9.4818e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-18.0, 1.1961e+00, -1.0843e+01, 6.9253e+01, -3.5778e+02, 1.4119e+03, -4.0511e+03, 8.0231e+03, -1.0279e+04, 7.6236e+03, -2.48e+03, 0.0, 0.0, 0.0, 0.0),
    5: (-34.379, 3.9894e-01, -3.0676e+00, 1.4994e+01, -6.0769e+01, 1.8503e+02, -3.952e+02, 5.4526e+02, -4.2568e+02, 1.4074e+02, -4.4231e-02, 0.0, 0.0, 0.0, 0.0),
    6: (-152110.0, 6.7487e-02, -3.1019e+00, 2.6719e+01, -2.3812e+02, 1.7243e+03, -9.1713e+03, 3.5052e+04, -9.5993e+04, 1.8779e+05, -2.5942e+05, 2.4665e+05, -1.5342e+05, 5.6202e+04, -9.1996e+03),
    7: (-23732.0, 4.7972e-01, -4.1146e+00, 2.8578e+01, -1.9011e+02, 9.6782e+02, -3.5761e+03, 9.5605e+03, -1.8608e+04, 2.64e+04, -2.7032e+04, 1.9467e+04, -9.3593e+03, 2.698e+03, -3.527e+02),
    8: (-2.6659, 1.2309e+00, -6.4096e+00, 3.7812e+01, -1.9736e+02, 7.6539e+02, -2.1285e+03, 4.2443e+03, -6.0843e+03, 6.2056e+03, -4.3348e+03, 1.8824e+03, -3.7237e+02, -3.4876e+01, 2.2095e+01),
    9: (-0.96627, -1.3787e+00, 1.3244e+01, -9.0984e+01, 4.495e+02, -1.596e+03, 4.1011e+03, -7.6737e+03, 1.0483e+04, -1.0421e+04, 7.4441e+03, -3.7188e+03, 1.2325e+03, -2.4335e+02, 2.1651e+01),
    10: (-25.873, 3.1352e-01, -2.6081e+00, 9.611e+00, -2.5155e+01, 4.8055e+01, -6.7037e+01, 6.831e+01, -5.0822e+01, 2.7472e+01, -1.0647e+01, 2.8778e+00, -5.1472e-01, 5.4711e-02, -2.6157e-03),
    11: (-4.9833, -1.7416e-02, -2.235e-01, 5.4261e-01, -7.6497e-01, 7.3753e-01, -5.0756e-01, 2.5339e-01, -9.2282e-02, 2.445e-02, -4.6534e-03, 6.1902e-04, -5.4587e-05, 2.8651e-06, -6.7711e-08),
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
