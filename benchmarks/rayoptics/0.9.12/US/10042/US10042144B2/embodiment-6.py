"""US10042144B2/embodiment-6: wide-angle lens, 9 elements, 10.3 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 10.3 / 2.88
HALF_FIELD = 64.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (79.416, 2.35, (1.58313, 59.4)),  # 1
    (14.047, 12.56, None),
    (67.65, 2.35, (1.59522, 67.7)),
    (14.208, 8.09, None),
    (18.52, 5.05, (2.00069, 25.5)),  # 5
    (28.878, 10.48, None),
    (15.666, 4.2, (1.73077, 40.5)),
    (-184.044, 1.25, (1.92286, 18.9)),
    (23.221, 2.0, None),
    (-213.499, 2.5, (1.48749, 70.2)),  # 10
    (-24.009, 1.65, None),
    (0.0, 0.55, None),  # 12: stop
    (22.907, 1.65, (1.55332, 71.7)),
    (-79.667, 8.89, None),
    (-57.566, 1.95, (1.497, 81.5)),  # 15
    (-23.283, 1.34, None),
    (-46.878, 1.65, (1.73077, 40.5)),
    (-132.459, 7.57, None),
    (0.0, 1.2, (1.51633, 64.1)),
    (0.0, 0.5, None),  # 20
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.05763, 1.96033e-05, -3.54949e-08, 1.76153e-10, -2.66654e-13),
    7: (0.0, -4.77795e-05, -4.38578e-08, -7.30949e-09, 7.79123e-11),
    14: (0.0, 2.78219e-06, -1.68836e-07, 0.0, 0.0),
    17: (5.18925, -1.16909e-04, -3.75379e-07, 2.4255e-09, -3.45395e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
