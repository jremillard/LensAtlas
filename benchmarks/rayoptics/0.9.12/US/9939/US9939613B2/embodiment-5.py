"""US9939613B2/embodiment-5: wide-angle lens, 5 elements, 2.594 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.594 / 2.9
HALF_FIELD = 80.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.7287, 0.6, (1.72916, 54.7)),  # 1
    (6.6309, 2.3, None),
    (-229.6326, 0.84, (1.5346, 56.3)),
    (2.6839, 2.85, None),
    (10.9309, 3.09, (1.6345, 23.9)),  # 5
    (-8.711, 0.47, None),
    (0.0, 0.0, None),  # 7: stop
    (5.8161, 2.4, (1.82115, 24.1)),
    (1.644, 2.95, (1.61881, 63.9)),
    (-4.1522, 4.355, None),  # 10
    (0.0, 0.9, (1.5168, 64.2)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (1000.0, 4.0763e-04, -4.09635e-07, -1.02624e-07, -1.36542e-08, -8.51123e-10, -6.47434e-12, -4.26061e-13),
    4: (-0.826237, 2.25543e-05, 2.23243e-04, 5.83952e-06, 3.73936e-06, 9.83906e-09, 0.0, 0.0),
    5: (-33.8965, 1.39142e-03, 1.25248e-04, -1.38836e-06, 4.35285e-06, 2.65445e-07, 0.0, 0.0),
    6: (1.07958, -8.10132e-04, 9.49817e-04, -3.72019e-05, 3.00728e-06, -5.9996e-07, -7.14312e-07, 3.29022e-07),
    8: (-0.622451, -2.20975e-03, -1.71634e-05, 8.30452e-04, -2.37223e-04, -8.76248e-05, 1.00417e-05, 1.81446e-05),
    9: (-0.891638, -8.12343e-03, -5.92764e-04, 8.23238e-04, -1.63472e-04, 9.70445e-06, 6.349e-06, -1.16995e-06),
    10: (-2.1198, -6.16754e-04, 4.65339e-04, -5.80184e-05, 3.77877e-06, -2.44485e-07, 5.3818e-07, -9.4425e-08),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
