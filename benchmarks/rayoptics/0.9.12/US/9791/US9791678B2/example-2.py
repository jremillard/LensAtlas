"""US9791678B2/example-2: camera lens, 12 elements, 18.5 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 18.5 / 4.14
HALF_FIELD = 39.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.2359, 1.5, (1.84666, 23.78)),  # 1
    (30.6944, 4.3, (1.755, 52.29)),
    (356.9766, 1.86219, None),
    (72.4189, 1.0, (1.816, 46.63)),
    (10.5122, 3.3, None),  # 5
    (-43.151, 1.0, (1.816, 46.63)),
    (19.0384, 0.5, None),
    (15.5655, 3.5, (1.85026, 32.35)),
    (-17.541, 1.0, (1.755, 52.29)),
    (51.2872, 10.30074, None),  # 10
    (0.0, 0.528, None),  # 11: stop
    (13.6167, 2.0, (1.618, 63.38)),
    (43.7716, 0.066, None),
    (12.6174, 3.0, (1.49782, 82.56)),
    (-20.2019, 1.0, (1.85026, 32.35)),  # 15
    (47.9127, 3.5409, None),
    (-16.8042, 1.6, (1.5168, 64.12)),
    (-12.4769, 0.1, None),
    (11.3233, 2.0, (1.5168, 64.12)),
    (34.3216, 0.6, None),  # 20
    (60.0, 1.0, (1.58913, 61.18)),
    (17.6665, 27.184377, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.451, 6.23785e-05, 8.93712e-07, -3.43635e-09, 1.85114e-10),
    21: (-143.7, -1.88342e-04, -3.20208e-06, 4.51585e-08, -4.69074e-10),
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
