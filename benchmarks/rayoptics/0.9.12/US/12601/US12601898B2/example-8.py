"""US12601898B2/example-8: telephoto lens, 12 elements, 145.51 mm, f/8.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 145.51 / 8.27
HALF_FIELD = 10.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.889, 1.5003, (1.64769, 33.84)),  # 1
    (110.1558, 0.0996, None),
    (16.3772, 3.4174, (1.497, 81.54)),
    (-131.3364, 0.0998, None),
    (-165.4946, 0.7496, (1.804, 46.56)),  # 5
    (73.4562, 1.7591, None),
    (22.8923, 0.7496, (1.95375, 32.32)),
    (10.7113, 2.4289, (1.497, 81.54)),
    (34.9713, 1.6409, None),
    (0.0, 2.8502, None),  # 10: stop
    (48.194, 0.7496, (1.497, 81.54)),
    (25.4164, 11.062, None),
    (-153.2728, 1.4995, (1.71736, 29.51)),
    (-9.7557, 0.7596, (1.6968, 56.2)),
    (21.4924, 1.679, None),  # 15
    (18.0406, 4.0098, (1.60342, 38.03)),
    (-11.991, 0.75, (1.755, 52.34)),
    (51.5332, 1.4996, None),
    (-158.6476, 2.0394, (1.73077, 40.51)),
    (-22.6813, 6.2159, None),  # 20
    (-13.0096, 0.9996, (1.94595, 17.98)),
    (-24.4761, 34.8473, None),
    (0.0, 3.2, (1.5168, 64.2)),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    19: (0.0, -2.12053e-05, 1.8044024e-06, 9.0456964e-07, 2.2148081e-08, -4.7325902e-08, 6.0374595e-09, 1.0529713e-10, -1.0817473e-11, -2.3351531e-13, 5.9108346e-15, 5.8926615e-16, 2.0548262e-18, 1.1384101e-21, -5.0892911e-24, 0.0, 0.0, 0.0),
    20: (0.0, -3.8823667e-05, 5.9301e-06, -9.1042134e-07, 1.7532241e-07, 1.9758712e-09, -5.0642656e-09, 5.4447896e-10, 1.0840451e-11, 2.3179875e-13, -8.0529223e-15, -8.8052875e-17, -8.4284292e-18, -2.487828e-21, 2.0106766e-23, 3.6697955e-25, -1.6079158e-27, -3.1199616e-29),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
