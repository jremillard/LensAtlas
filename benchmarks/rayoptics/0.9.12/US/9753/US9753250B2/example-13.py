"""US9753250B2/example-13: camera lens, 14 elements, 35.7 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 35.7 / 1.45
HALF_FIELD = 33.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.758, 2.0, (1.48749, 70.23)),  # 1
    (26.475, 12.85, None),
    (-67.428, 2.0, (1.8061, 40.92)),
    (-114.676, 5.55, None),
    (111.557, 5.92, (2.00178, 19.32)),  # 5
    (-61.484, 1.5, (1.64769, 33.79)),
    (60.217, 4.84, None),
    (-70.635, 1.5, (1.85478, 24.8)),
    (71.791, 7.24, (1.72916, 54.68)),
    (-61.101, 0.2, None),  # 10
    (92.804, 8.03, (1.72916, 54.68)),
    (-54.279, 0.2, None),
    (74.086, 6.62, (1.72916, 54.68)),
    (-71.438, 1.5, (1.85478, 24.8)),
    (204.074, 2.0, None),  # 15
    (0.0, 4.0, None),  # 16: stop
    (147.149, 1.5, (1.58313, 59.38)),
    (30.72, 14.35, None),
    (83.25, 6.51, (1.497, 81.61)),
    (-47.602, 0.2, None),  # 20
    (59.033, 5.11, (1.72916, 54.68)),
    (-417.245, 0.2, None),
    (40.393, 2.0, (1.54814, 45.79)),
    (23.631, 11.12, None),
    (-53.621, 1.5, (1.54814, 45.79)),  # 25
    (-250.939, 13.06, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 5.07906e-06, 9.51877e-10, 5.55452e-12),
    17: (0.0, -2.57496e-06, -5.11833e-09, 0.0),
    18: (0.0, -5.01512e-07, -6.36618e-09, -8.84629e-12),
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
