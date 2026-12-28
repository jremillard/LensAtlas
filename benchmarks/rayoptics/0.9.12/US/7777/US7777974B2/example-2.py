"""US7777974B2/example-2: camera lens, 11 elements, 62 mm, f/3.05. RayOptics 0.9.12.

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
EPD = 62 / 3.05
HALF_FIELD = 19.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (77.161, 1.2, (1.6228, 57.03)),  # 1
    (21.083, 4.36, None),
    (26.415, 4.45, (1.834, 37.17)),
    (-94.687, 1.59, None),
    (23.149, 2.88, (1.603, 65.47)),  # 5
    (74.335, 1.19, None),
    (-116.105, 1.2, (1.72825, 28.46)),
    (20.056, 2.92, None),
    (0.0, 4.47, None),  # 9: stop
    (-38.008, 1.2, (1.78472, 25.68)),  # 10
    (155.775, 3.83, (1.795, 45.3)),
    (-28.126, 0.2, None),
    (317.461, 2.26, (1.816, 46.63)),
    (-61.987, 1.5, None),
    (-209.108, 1.84, (1.84666, 23.78)),  # 15
    (-71.146, 1.2, (1.6968, 55.52)),
    (30.031, 13.06, None),
    (51.485, 5.55, (1.6228, 57.03)),
    (-102.566, 3.38, (1.84666, 23.78)),
    (-155.457, 38.008007, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.0513, -3.3372e-06, -4.3043e-09, 9.7535e-11, -5.9305e-13),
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
