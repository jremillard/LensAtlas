"""US7777974B2/table-1: camera lens, 11 elements, 61 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 61 / 2.88
HALF_FIELD = 19.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (52.577, 1.6, (1.755, 52.29)),  # 1
    (20.99, 3.0, None),
    (25.493, 4.5, (1.816, 46.63)),
    (-131.416, 0.1, None),
    (22.565, 2.8, (1.6516, 58.54)),  # 5
    (56.814, 1.5, None),
    (638.364, 1.1, (1.62004, 36.3)),
    (17.844, 3.2, None),
    (0.0, 4.0, None),  # 9: stop
    (-28.971, 1.0, (1.72825, 28.46)),  # 10
    (182.076, 4.8, (1.6968, 55.52)),
    (-25.71, 0.1, None),
    (527.863, 2.9, (1.717, 47.93)),
    (-49.997, 1.2, None),
    (-152.015, 2.5, (1.84666, 23.78)),  # 15
    (-29.039, 2.0, (1.804, 46.58)),
    (31.559, 6.5, None),
    (50.834, 6.5, (1.804, 46.58)),
    (-37.67, 2.0, (1.84666, 23.78)),
    (-145.491, 39.989285, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    17: (0.0, -2.4716e-06, -1.4235e-09),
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
