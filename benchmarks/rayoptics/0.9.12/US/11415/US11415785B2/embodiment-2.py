"""US11415785B2/embodiment-2: wide-angle lens, 14 elements, 14.42 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 14.42 / 2.88
HALF_FIELD = 56.32

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.756, 2.92, (1.59201, 67)),  # 1
    (12.372, 4.57, None),
    (21.515, 1.18, (1.437, 95.1)),
    (11.286, 12.0, None),
    (-12.27, 1.7, (1.80518, 25.4)),  # 5
    (-21.078, 0.23, None),
    (141.18, 4.06, (1.76182, 26.5)),
    (-10.76, 1.17, (1.86966, 20)),
    (-19.73, 2.3, None),
    (0.0, 3.06, None),  # 10: stop
    (24.295, 2.98, (1.71736, 29.5)),
    (-65.853, 1.4, (1.834, 37.2)),
    (11.575, 8.03, (1.56384, 60.7)),
    (-108.349, 0.18, None),
    (130.627, 2.79, (1.6935, 50.8)),  # 15
    (-59.828, 0.18, None),
    (39.992, 8.19, (1.43875, 94.7)),
    (-16.891, 0.23, None),
    (-27.964, 1.15, (1.91082, 35.3)),
    (39.183, 6.83, (1.497, 81.5)),  # 20
    (-18.801, 0.18, None),
    (-34.154, 2.0, (1.80625, 40.9)),
    (-96.071, 2.38, None),
    (-28.506, 4.59, (1.497, 81.5)),
    (-21.803, 17.29, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.88105, 4.13105e-05, -1.31037e-07, 2.78457e-10, -3.61787e-13, 2.38355e-16),
    2: (-0.487711, 2.35558e-05, 1.88364e-07, -6.66822e-10, -8.2764e-12, 6.41862e-15),
    22: (-5.35923, -8.06317e-05, -1.66406e-07, 3.00434e-09, -3.24408e-11, 1.13006e-13),
    23: (-527.82, -5.82046e-05, 6.81299e-07, -4.15659e-09, 1.42969e-11, -1.59805e-14),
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
