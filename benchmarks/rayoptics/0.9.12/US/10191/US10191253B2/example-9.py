"""US10191253B2/example-9: camera lens, 12 elements, 14.43 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 14.43 / 1.28
HALF_FIELD = 41.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.036, 1.5, (1.48749, 70.23)),  # 1
    (18.798, 3.57, None),
    (31.519, 1.5, (1.437, 95)),
    (18.954, 3.09, None),
    (33.264, 4.23, (2.001, 29.14)),  # 5
    (-654.148, 1.0, (1.57135, 52.95)),
    (14.026, 9.91, None),
    (-16.426, 1.2, (1.85478, 24.8)),
    (36.552, 5.68, (1.72916, 54.68)),
    (-27.504, 0.41, None),  # 10
    (921.803, 4.77, (2.001, 29.14)),
    (-29.779, 0.5, None),
    (33.641, 3.87, (1.72916, 54.68)),
    (802.835, 1.49, None),
    (0.0, 4.1, None),  # 15: stop
    (128.134, 1.2, (1.88202, 37.22)),
    (25.19, 7.77, None),
    (45.242, 5.17, (1.6935, 53.21)),
    (-30.726, 2.1, None),
    (180.235, 1.5, (1.85478, 24.8)),  # 20
    (24.427, 7.24, (1.497, 81.61)),
    (-27.24, 12.81, None),
    (0.0, 2.66, (1.51633, 64.14)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.35489e-05, 2.08977e-07, -5.75192e-10),
    17: (0.0, -1.64225e-05, 2.02401e-07, -4.53593e-10),
    18: (0.0, -4.7662e-06, 2.89813e-09, 1.65972e-12),
    19: (0.0, 1.85762e-05, -1.85673e-08, -2.32249e-12),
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
