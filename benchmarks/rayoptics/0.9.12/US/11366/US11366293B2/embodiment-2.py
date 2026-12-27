"""US11366293B2/embodiment-2: wide-angle lens, 4 elements, 1.216 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.216 / 2.2
HALF_FIELD = 51.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.772, None),  # 1: stop
    (1.747, 0.615, (1.67, 19.39)),
    (0.558, 0.162, None),
    (2.425, 0.778, (1.5444, 55.82)),
    (0.808, 0.04, None),  # 5
    (0.342, 0.65, (1.5444, 55.82)),
    (-0.489, 0.148, None),
    (-0.295, 0.657, (1.67, 19.39)),
    (-0.664, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.698, 4.2995e-01, -3.4982e-01, 7.1382e-01, -1.2629e+00, 1.7259e+00, -1.1741e+00, 2.9074e-01),
    3: (-21.149, 1.3827e+01, -2.1415e+02, 3.3021e+03, -3.2973e+04, 2.0805e+05, -6.9848e+05, 9.3358e+05),
    4: (-104.01, 1.1279e+00, -8.7882e+00, 1.1143e+02, -6.6465e+02, 4.4447e+02, 8.8373e+03, -2.0164e+04),
    5: (-55.171, -1.0046e+01, 7.9565e+01, -5.1195e+02, 2.2267e+03, -5.9986e+03, 8.8981e+03, -5.4505e+03),
    6: (-6.6483, -1.6826e+00, 7.2401e+00, -3.2011e+01, 1.0151e+02, -1.9014e+02, 1.7655e+02, -6.1788e+01),
    7: (-0.97475, 5.0668e+00, -3.5681e+01, 1.6142e+02, -4.6731e+02, 8.2505e+02, -8.1634e+02, 3.4938e+02),
    8: (-3.3038, -1.549e+00, 6.6562e+00, -1.3361e+01, 1.3689e+01, -2.5311e+01, 4.7988e+01, -2.8755e+01),
    9: (-4.2379, -4.1328e-01, 1.8587e+00, -2.4766e+00, 7.9714e-01, 1.0163e+00, -9.7743e-01, 2.5158e-01),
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
