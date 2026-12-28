"""US12724252B2/example-2: wide-angle lens, 9 elements, 18.4 mm, f/5.71. RayOptics 0.9.12.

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
EPD = 18.4 / 5.71
HALF_FIELD = 49.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-129.182, 1.0, (1.741, 52.76)),  # 1
    (9.532, 0.05, (1.56093, 36.64)),
    (6.858, 2.538, None),
    (13.334, 2.3, (1.90265, 35.72)),
    (47.321, 8.735, None),  # 5
    (0.0, 1.0, None),
    (0.0, 0.7, None),  # 7: stop
    (6.988, 2.376, (1.496997, 81.61)),
    (-53.107, 0.374, None),
    (15.475, 1.767, (1.531131, 55.75)),  # 10
    (16.211, 0.69, None),
    (-29.593, 2.194, (1.496997, 81.61)),
    (-6.685, 0.9, (1.882023, 37.22)),
    (-20.145, 7.509, None),
    (-10.562, 1.2, (1.882023, 37.22)),  # 15
    (-14.452, 4.438, None),
    (113.759, 3.01, (1.95375, 32.33)),
    (-168.33, 8.57485, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.519, -1.0183e-04, -1.2459e-06, 3.6115e-09, -1.9727e-10),
    10: (0.0, -3.4705e-04, 1.3896e-06, -2.7121e-08, 2.489e-08),
    11: (0.0, -6.4815e-04, -6.7139e-06, 9.0303e-08, 5.7656e-08),
    14: (0.0, 5.7814e-04, 1.3551e-05, 2.3393e-07, -5.2514e-09),
    15: (-0.259, 3.4284e-04, -2.9692e-06, 9.9964e-09, -1.3394e-10),
    16: (0.217, 3.4208e-04, -2.1674e-06, 1.438e-09, 2.002e-11),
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
