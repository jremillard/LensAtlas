"""US9625688B2/embodiment-2: camera lens, 10 elements, 34.49 mm, f/2.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 34.49 / 2.02
HALF_FIELD = 32.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.46, 2.0, (1.62299, 58.2)),  # 1
    (34.266, 4.76, None),
    (93.71, 4.21, (1.7725, 49.6)),
    (-524.055, 9.95, None),
    (68.381, 1.5, (1.60562, 43.7)),  # 5
    (22.966, 7.04, None),
    (27.744, 6.32, (1.83481, 42.7)),
    (-106.109, 2.76, None),
    (-52.472, 3.53, (1.834, 37.2)),
    (-23.397, 1.1, (1.59551, 39.2)),  # 10
    (36.125, 3.72, None),
    (0.0, 2.35, None),  # 12: stop
    (72.096, 2.3, (1.72916, 54.7)),
    (-124.797, 5.65, None),
    (-14.42, 1.0, (1.78472, 25.7)),  # 15
    (-102.223, 3.96, (1.83481, 42.7)),
    (-20.023, 0.2, None),
    (-58.818, 4.29, (1.58313, 59.4)),
    (-20.458, 37.591539, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -1.82729e-05, 3.11467e-08, -5.17296e-10, 2.93372e-12, -5.92984e-15),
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
