"""US9915803B2/example-2: camera lens, 8 elements, 1 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 1 / 2.88
HALF_FIELD = 38.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.5432, 0.0656, (1.57957, 53.74)),  # 1
    (0.5326, 0.4071, None),
    (0.6168, 0.142, (1.7725, 49.62)),
    (1.1916, 0.1256, None),
    (0.0, 0.0642, None),  # 5: stop
    (0.8504, 0.0328, (1.7552, 27.57)),
    (0.5357, 0.1398, (1.83481, 42.73)),
    (-3.2045, 0.0164, None),
    (4.7788, 0.0328, (1.69895, 30.13)),
    (1.2177, 0.1093, None),  # 10
    (-0.6377, 0.0382, (1.74077, 27.74)),
    (1.3832, 0.1011, (1.883, 40.66)),
    (-3.4888, 0.0109, None),
    (-6.4196, 0.0819, (1.7905, 45.01)),
    (-1.0007, 0.729, None),  # 15
    (0.0, 0.1, (1.5168, 64.2)),
    (0.0, 0.0803, None),
    (0.0, 0.0382, (1.5168, 64.2)),
    (0.0, 0.0382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 1.2112e+00, 4.137e+00, 1.1038e+00, -1.0369e+01),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
