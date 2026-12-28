"""US11209619B2/embodiment-3: miniature camera lens, 3 elements, 2.309 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.309 / 2.2
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.088, None),  # 1: stop
    (1.013, 0.482, (1.5446, 56.04)),
    (92.873, 0.262, None),
    (-0.666, 0.231, (1.6614, 20.41)),
    (-1.011, 0.328, None),  # 5
    (1.338, 0.638, (1.5352, 56.12)),
    (1.629, 0.574, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.16, 1.1736e+00, -9.1032e+00, 9.1298e+01, -5.9403e+02, 2.0419e+03, -3.3938e+03, 1.934e+03),
    3: (-941.34, -9.928e-01, 1.0721e+01, -1.6128e+02, 1.1794e+03, -4.69e+03, 9.5919e+03, -7.8596e+03),
    4: (-0.41413, -5.2655e-01, -7.6669e-01, -1.9175e+01, 8.0428e+02, -6.1135e+03, 2.0197e+04, -2.5684e+04),
    5: (-1.1665, -9.9525e-01, 5.7388e+00, -3.9064e+00, -1.0704e+02, 8.1652e+02, -2.1372e+03, 1.8929e+03),
    6: (-18.332, -1.7052e-01, -9.5777e-02, 3.8448e-01, -3.252e-01, 1.0994e-01, -9.2553e-03, -1.4525e-03),
    7: (-0.86872, -3.3753e-01, 9.4467e-02, 1.3692e-01, -2.4207e-01, 1.6429e-01, -5.3198e-02, 6.6624e-03),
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
