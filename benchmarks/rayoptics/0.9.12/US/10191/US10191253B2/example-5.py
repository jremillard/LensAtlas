"""US10191253B2/example-5: camera lens, 13 elements, 17.27 mm, f/1.29. RayOptics 0.9.12.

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
EPD = 17.27 / 1.29
HALF_FIELD = 36.325

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.0, 1.5, (1.48749, 70.23)),  # 1
    (14.959, 10.01, None),
    (284.838, 1.2, (1.497, 81.61)),
    (24.501, 1.55, None),
    (30.509, 6.26, (2.00069, 25.46)),  # 5
    (-32.686, 1.3, (1.58144, 40.75)),
    (22.918, 4.8, None),
    (-27.864, 1.2, (1.85478, 24.8)),
    (25.04, 6.47, (1.6968, 55.53)),
    (-34.741, 0.2, None),  # 10
    (55.767, 5.17, (1.72916, 54.68)),
    (-35.759, 0.2, None),
    (36.555, 3.19, (1.43875, 94.93)),
    (4229.057, 0.62, None),
    (0.0, 3.41, None),  # 15: stop
    (112.818, 1.2, (1.854, 40.39)),
    (25.701, 9.16, None),
    (70.785, 3.81, (1.72916, 54.68)),
    (-48.006, 0.2, None),
    (28.778, 5.11, (2.001, 29.13)),  # 20
    (-53.599, 1.2, (1.85478, 24.8)),
    (18.702, 1.95, None),
    (38.612, 2.63, (1.72916, 54.68)),
    (13210.087, 11.35, None),
    (0.0, 2.66, (1.51633, 64.14)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.9827e-05, -1.62289e-08, -6.87416e-11),
    4: (0.0, -4.30732e-06, -4.24639e-08, -4.55491e-11),
    16: (0.0, -1.79188e-06, 1.11638e-10, 0.0),
    17: (0.0, 3.97297e-06, -1.99307e-10, 0.0),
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
