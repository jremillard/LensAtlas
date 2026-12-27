"""US9753250B2/example-3: wide-angle lens, 11 elements, 22 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 22 / 2.03
HALF_FIELD = 47.535

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (43.278, 1.5, (1.48749, 70.23)),  # 1
    (13.009, 11.72, None),
    (6799.855, 1.5, (1.497, 81.54)),
    (42.755, 1.09, None),
    (149.037, 4.35, (1.85135, 40.1)),  # 5
    (-36.53, 0.15, None),
    (-73.84, 1.5, (1.58313, 59.38)),
    (49.054, 3.99, None),
    (-55.203, 1.5, (1.76182, 26.52)),
    (49.884, 4.48, (1.741, 52.64)),  # 10
    (-33.032, 0.15, None),
    (81.226, 5.15, (1.59282, 68.63)),
    (-22.609, 1.0, None),
    (0.0, 4.0, None),  # 14: stop
    (57.475, 1.2, (1.58313, 59.38)),  # 15
    (21.666, 7.06, None),
    (56.847, 5.7, (1.59282, 68.63)),
    (-25.342, 0.15, None),
    (271.005, 2.09, (1.8061, 40.92)),
    (-68.583, 1.5, (1.68893, 31.07)),  # 20
    (30.211, 19.72, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.94194e-05, 6.49186e-08, -1.59734e-10),
    8: (0.0, 1e-05, 1.36684e-07, -2.61963e-10),
    15: (0.0, 2.02843e-06, -9.02456e-08, 0.0),
    16: (0.0, 7.51564e-06, -8.34159e-08, 0.0),
    19: (0.0, -1.56339e-05, 0.0, 0.0),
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
