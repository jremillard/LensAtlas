"""US11366292B2/embodiment-2: miniature camera lens, 3 elements, 2.229 mm, f/2.47. RayOptics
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
EPD = 2.229 / 2.47
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.402, None),  # 1: stop
    (2.008, 0.471, (1.5444, 55.82)),
    (-1.535, 0.314, None),
    (-0.935, 0.295, (1.661, 20.53)),
    (-3.271, 0.266, None),  # 5
    (0.924, 0.788, (1.5346, 55.69)),
    (1.19, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-92.514, 8.6913e-01, -8.1391e+00, 9.2899e+00, 4.4691e+02, -5.6111e+03, 3.4004e+04, -1.168e+05, 2.1671e+05, -1.6942e+05),
    3: (-32.785, -1.7321e+00, 8.6046e+00, -6.8684e+01, 2.9133e+02, 1.4748e+03, -2.8e+04, 1.6037e+05, -4.2961e+05, 4.5317e+05),
    4: (-7.1749, -2.169e+00, 1.7789e+01, -1.1798e+02, 6.4519e+02, -2.0466e+03, 2.5748e+03, 2.9456e+03, -1.2161e+04, 1.004e+04),
    5: (-43.541, -2.1934e+00, 1.7965e+01, -1.3227e+02, 8.1523e+02, -3.427e+03, 9.3251e+03, -1.5542e+04, 1.4208e+04, -5.3406e+03),
    6: (-16.69, 3.589e-01, -5.3134e+00, 2.3261e+01, -6.2162e+01, 1.0681e+02, -1.1661e+02, 7.6978e+01, -2.7672e+01, 4.1302e+00),
    7: (-9.711, 1.2016e-01, -9.4931e-01, 1.877e+00, -2.1193e+00, 1.4442e+00, -5.9068e-01, 1.3745e-01, -1.6227e-02, 7.452e-04),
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
