"""US10191253B2/example-4: camera lens, 13 elements, 17.27 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 17.27 / 1.29
HALF_FIELD = 36.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.946, 1.5, (1.48749, 70.23)),  # 1
    (14.406, 9.15, None),
    (130.753, 1.2, (1.58313, 59.38)),
    (27.135, 0.76, None),
    (28.653, 6.18, (2.00069, 25.46)),  # 5
    (-33.821, 1.2, (1.58144, 40.75)),
    (20.407, 5.07, None),
    (-25.734, 1.2, (1.80518, 25.42)),
    (25.0, 6.18, (1.6968, 55.53)),
    (-35.122, 0.2, None),  # 10
    (63.389, 5.66, (1.72916, 54.68)),
    (-31.891, 0.7, None),
    (0.0, 0.4, None),  # 13: stop
    (35.85, 2.94, (1.497, 81.61)),
    (244.348, 2.62, None),  # 15
    (92.337, 1.2, (1.854, 40.39)),
    (25.577, 9.83, None),
    (54.229, 4.71, (1.59522, 67.74)),
    (-43.438, 0.2, None),
    (30.927, 5.69, (2.001, 29.13)),  # 20
    (-89.137, 1.2, (1.80518, 25.42)),
    (18.359, 1.76, None),
    (36.962, 2.79, (1.72916, 54.68)),
    (1389.522, 11.49, None),
    (0.0, 2.66, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.99067e-05, 6.32029e-09, -1.75482e-10),
    4: (0.0, -5.579e-06, -7.59483e-09, -1.60555e-10),
    16: (0.0, -2.381e-06, 4.81486e-09, -7.43803e-14),
    17: (0.0, 3.21789e-06, 3.58266e-09, 7.48716e-12),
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
