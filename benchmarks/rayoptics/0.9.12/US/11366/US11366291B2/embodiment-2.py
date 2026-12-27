"""US11366291B2/embodiment-2: miniature camera lens, 3 elements, 1.892 mm, f/2.44. RayOptics
0.9.12.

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
EPD = 1.892 / 2.44
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.049, None),  # 1: stop
    (1.249, 0.434, (1.5444, 55.82)),
    (-2.382, 0.285, None),
    (-0.827, 0.291, (1.6449, 22.54)),
    (-4.008, 0.227, None),  # 5
    (0.661, 0.606, (1.5444, 55.82)),
    (0.965, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.54441, -2.7306e-01, -6.7196e-01, -3.5562e+00, -1.2227e+02, 3.3734e+03, -4.1472e+04, 2.6566e+05, -8.7331e+05, 1.1452e+06),
    3: (0.64037, -8.2094e-01, -3.1659e+00, 8.678e+01, -1.5487e+03, 1.6029e+04, -1.0045e+05, 3.7533e+05, -7.7015e+05, 6.662e+05),
    4: (0.42371, -2.0914e+00, 2.3161e+01, -2.153e+02, 1.5941e+03, -6.2987e+03, 9.8218e+03, 1.1054e+04, -5.8199e+04, 5.5822e+04),
    5: (15.441, -3.4527e+00, 2.7527e+01, -1.8527e+02, 1.0463e+03, -4.2118e+03, 1.1911e+04, -2.2529e+04, 2.5261e+04, -1.2566e+04),
    6: (-6.4038, -3.611e-01, -3.2388e-01, 1.6094e+00, -1.4654e+00, -8.6233e-01, 2.7518e+00, -2.2627e+00, 8.4542e-01, -1.2332e-01),
    7: (-1.0336, -5.5215e-01, 1.5216e-01, 4.4984e-01, -7.7647e-01, 6.4409e-01, -3.2129e-01, 9.6717e-02, -1.602e-02, 1.1036e-03),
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
