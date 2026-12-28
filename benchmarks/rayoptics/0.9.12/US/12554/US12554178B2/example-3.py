"""US12554178B2/example-3: telephoto lens, 17 elements, 193.86 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 193.86 / 2.88
HALF_FIELD = 6.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (248.262, 3.7, (1.48749, 70.2)),  # 1
    (1040.268, 0.16, None),
    (89.135, 9.61, (1.497, 81.5)),
    (-466.47, 0.16, None),
    (76.591, 10.21, (1.497, 81.5)),  # 5
    (-256.118, 5.43, (1.77633, 50)),
    (161.387, 23.04, None),
    (46.441, 1.97, (1.87912, 39.4)),
    (29.971, 7.12, (1.49626, 82.2)),
    (256.375, 2.53, None),  # 10
    (0.0, 2.88, None),  # 11: stop
    (5386.597, 1.77, (1.84051, 31.4)),
    (40.149, 3.39, None),
    (-179.195, 1.77, (1.85486, 41.9)),
    (43.546, 4.34, (1.91994, 19)),  # 15
    (3763.832, 15.23, None),
    (169.526, 7.19, (1.92302, 18.9)),
    (68.493, 1.91, None),
    (62.961, 6.27, (1.58313, 59.4)),
    (-57.081, 1.87, None),  # 20
    (40.089, 5.73, (1.497, 81.5)),
    (-65.762, 1.72, None),
    (-96.55, 1.81, (1.58313, 59.4)),
    (32.706, 6.19, None),
    (-53.257, 1.99, (1.49691, 81.7)),  # 25
    (80.104, 2.95, None),
    (273.792, 10.01, (1.56045, 44.6)),
    (-33.197, 6.36, None),
    (-31.476, 2.0, (1.4967, 81.9)),
    (103.437, 0.13, None),  # 30
    (45.287, 6.83, (1.51332, 56.3)),
    (-275.551, 26.48, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 3.6569e-06, -4.0139e-09, 3.99705e-12, -3.36245e-16),
    21: (0.0, 1.2301e-06, 1.30868e-08, -8.01089e-11, 2.13661e-13),
    22: (0.0, 6.54254e-07, 1.19822e-08, -6.86727e-11, 1.78656e-13),
    24: (0.0, -1.78967e-06, 1.24701e-08, -4.27471e-11, 9.31861e-14),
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
