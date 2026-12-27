"""US11366293B2/embodiment-4: wide-angle lens, 4 elements, 1.213 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.213 / 2.2
HALF_FIELD = 51.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.37, None),  # 1: stop
    (2.961, 0.268, (1.6153, 25.94)),
    (0.991, 0.14, None),
    (6.861, 0.956, (1.5444, 55.82)),
    (1.114, 0.068, None),  # 5
    (0.443, 0.82, (1.5444, 55.82)),
    (-0.737, 0.237, None),
    (-0.338, 0.337, (1.67, 19.39)),
    (-0.571, 0.381, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.177, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-99.0, 1.5206e+00, -5.8205e+00, 3.7849e+01, -1.8708e+02, 5.8982e+02, -9.9361e+02, 6.4797e+02),
    3: (6.8804, 1.7396e+00, -3.0387e+01, 1.0505e+03, -2.4167e+04, 3.1384e+05, -2.1288e+06, 5.685e+06),
    4: (-5.0214, 2.7039e-01, 4.7739e+00, -1.0447e+02, 1.32e+03, -8.5934e+03, 2.6701e+04, -3.1125e+04),
    5: (-50.552, -3.1638e+00, 1.1461e+01, -4.1827e+01, 9.9336e+01, -1.3183e+02, 7.0136e+01, 4.8319e+00),
    6: (-5.0783, 1.4547e-01, -9.0154e-01, 3.1679e+00, -1.0983e+01, 2.0843e+01, -1.9362e+01, 6.5493e+00),
    7: (-1.1647, 1.4656e+00, -4.2493e+00, 1.0986e+01, -2.8006e+01, 4.6586e+01, -4.0902e+01, 1.4441e+01),
    8: (-1.9989, -1.144e+00, 1.0354e+01, -3.4991e+01, 6.5362e+01, -7.2206e+01, 4.3969e+01, -1.1201e+01),
    9: (-3.7566, -1.3033e+00, 6.897e+00, -1.287e+01, 1.26e+01, -6.8766e+00, 1.9494e+00, -2.1767e-01),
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
