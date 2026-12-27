"""US10830991B2/example-4: camera lens, 13 elements, 16.9 mm, f/1.43. RayOptics 0.9.12.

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
EPD = 16.9 / 1.43
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (102.262, 2.0, (1.51633, 64.14)),  # 1
    (15.444, 11.63, None),
    (-19.694, 1.5, (1.71545, 33.68)),
    (117.851, 3.59, (1.98617, 28.6)),
    (-24.191, 5.59, None),  # 5
    (-19.486, 3.35, (1.66041, 58.22)),
    (-13.479, 1.5, (1.738, 32.26)),
    (-5708.705, 3.0, (1.87667, 33.26)),
    (-44.786, 0.4, None),
    (94.919, 4.17, (1.84666, 23.78)),  # 10
    (-65.478, 1.2, None),
    (0.0, 1.2, None),  # 12: stop
    (39.903, 4.34, (1.72916, 54.68)),
    (-132.248, 0.41, None),
    (32.534, 5.92, (1.72916, 54.68)),  # 15
    (-33.075, 1.5, (1.84666, 23.78)),
    (20.135, 8.91, None),
    (-576.372, 2.0, (1.88202, 37.22)),
    (208.102, 3.84, None),
    (189.054, 6.01, (1.72916, 54.68)),  # 20
    (-19.946, 2.1, None),
    (112.017, 2.0, (1.85478, 24.8)),
    (83.482, 10.65, None),
    (0.0, 4.0, (1.51633, 64.1)),
    (0.0, 0.8, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.926, 1.98735e-05, 2.12872e-08, 0.0),
    18: (0.0, -5.87962e-05, -3.15433e-07, 5.54064e-10),
    19: (0.0, -9.13484e-06, -2.28819e-07, 1.25592e-09),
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
