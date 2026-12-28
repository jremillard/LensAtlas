"""US12669702B2/example-4: camera lens, 15 elements, 34 mm, f/1.45. RayOptics 0.9.12.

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
EPD = 34 / 1.45
HALF_FIELD = 32.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1008.881, 2.2, (1.58313, 59.4)),  # 1
    (37.867, 9.77, None),
    (-33.792, 2.26, (1.51633, 64.1)),
    (150.22, 0.92, None),
    (56.563, 11.24, (1.72916, 54.7)),  # 5
    (-25.521, 1.4, (1.85478, 24.8)),
    (-47.329, 5.0, None),
    (69.263, 4.62, (1.92286, 20.9)),
    (-143.958, 1.4, (1.77047, 29.7)),
    (-372.741, 1.0, None),  # 10
    (34.774, 6.44, (1.59522, 67.7)),
    (-159.435, 1.2, (1.77047, 29.7)),
    (39.476, 4.14, None),
    (0.0, 9.61, None),  # 14: stop
    (-20.038, 1.2, (1.77047, 29.7)),  # 15
    (65.751, 3.53, (1.59522, 67.7)),
    (-138.789, 0.15, None),
    (69.921, 9.71, (1.59522, 67.7)),
    (-32.397, 0.15, None),
    (99.627, 7.27, (1.7645, 49.1)),  # 20
    (-39.978, 1.0, None),
    (312.128, 7.93, (2.001, 29.1)),
    (-44.888, 1.2, (1.738, 32.3)),
    (49.387, 7.45, None),
    (-38.427, 1.2, (1.6134, 44.3)),  # 25
    (-100.507, 11.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.40116e-06, 3.0375e-10, 2.83362e-11, 0.0),
    20: (0.0, -7.2552e-06, -5.03423e-09, -4.0655e-12, 1.24966e-14),
    21: (0.0, 4.93121e-06, -4.25761e-09, -7.38139e-12, 3.02796e-14),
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
