"""US11567296B2/embodiment-5: miniature camera lens, 4 elements, 2.822 mm, f/2.04. RayOptics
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
EPD = 2.822 / 2.04
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.403, 0.802, (1.5444, 55.82)),
    (156.843, 0.251, None),
    (-1.917, 0.291, (1.6359, 23.82)),
    (-9.986, 0.234, None),  # 5
    (21.102, 0.668, (1.5444, 55.82)),
    (-0.762, 0.048, None),
    (2.828, 0.35, (1.5438, 56.03)),
    (0.563, 0.506, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.4593, 2.0878e-01, 7.4588e-01, -7.8961e+00, 3.5555e+01, -8.8912e+01, 1.1603e+02, -6.1859e+01),
    3: (997.71, -2.7407e-01, -1.549e-02, -1.5315e-01, -1.3824e+00, 2.9653e+00, 1.5325e+00, -4.3968e+00),
    4: (-46.752, -1.138e+00, 1.3838e+00, -2.3102e+00, 8.9457e+00, -2.1246e+01, 3.021e+01, -1.924e+01),
    5: (50.186, -2.5708e-01, -7.3865e-01, 5.3829e+00, -1.4297e+01, 2.2599e+01, -1.8661e+01, 6.1077e+00),
    6: (-10.236, 1.6693e-01, -6.5662e-01, 1.185e+00, -1.2115e+00, 6.9651e-01, -2.1019e-01, 1.9958e-02),
    7: (-1.1545, 8.5232e-01, -1.6828e+00, 2.2238e+00, -1.6534e+00, 6.9132e-01, -1.5661e-01, 1.5138e-02),
    8: (-217.81, -3.064e-01, -8.395e-02, 4.4942e-01, -3.5547e-01, 1.3226e-01, -2.4666e-02, 1.8588e-03),
    9: (-5.2225, -3.0017e-01, 2.9812e-01, -2.1625e-01, 1.0328e-01, -3.0315e-02, 4.8819e-03, -3.2744e-04),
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
