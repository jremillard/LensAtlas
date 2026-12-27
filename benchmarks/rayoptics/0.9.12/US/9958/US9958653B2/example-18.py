"""US9958653B2/example-18: camera lens, 13 elements, 14.43 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 14.43 / 1.29
HALF_FIELD = 41.405

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.929, 1.5, (1.48749, 70.23)),  # 1
    (17.901, 4.0, None),
    (24.421, 1.5, (1.497, 81.61)),
    (14.462, 5.17, None),
    (52.566, 1.5, (1.437, 95)),  # 5
    (28.072, 5.41, (2.001, 29.14)),
    (-71.603, 1.0, (1.51633, 64.14)),
    (15.139, 7.33, None),
    (-18.586, 1.2, (1.85478, 24.8)),
    (21.871, 5.95, (1.72916, 54.68)),  # 10
    (-29.638, 1.4, None),
    (0.0, 1.0, None),  # 12: stop
    (94.121, 5.54, (2.001, 29.14)),
    (-29.643, 0.4, None),
    (27.732, 7.76, (1.497, 81.61)),  # 15
    (-24.212, 1.2, (2.001, 29.14)),
    (-99.919, 2.1, None),
    (65.587, 1.2, (1.88202, 37.22)),
    (24.192, 7.58, None),
    (32.429, 7.04, (1.59201, 67.02)),  # 20
    (-18.988, 2.1, None),
    (-70.072, 1.5, (1.85478, 24.8)),
    (-618.266, 11.44, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.85778e-05, -2.66707e-07, 5.45926e-10),
    4: (0.0, 1.59076e-05, -3.30881e-07, -4.15775e-11),
    18: (0.0, 2.16423e-05, -8.58061e-09, -1.86603e-11),
    19: (0.0, 2.63675e-05, 2.34271e-08, -1.58562e-10),
    20: (0.0, -8.13151e-06, 3.39928e-08, -5.41088e-11),
    21: (0.0, 4.56091e-05, -3.72661e-08, 2.01968e-10),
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
