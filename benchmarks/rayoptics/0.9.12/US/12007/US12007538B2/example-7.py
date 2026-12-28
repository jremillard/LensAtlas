"""US12007538B2/example-7: camera lens, 16 elements, 34.98 mm, f/1.42. RayOptics 0.9.12.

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
EPD = 34.98 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (67.449, 1.8, (1.68358, 57.1)),  # 1
    (28.221, 8.33, None),
    (96.54, 8.89, (1.99684, 24.5)),
    (-102.08, 1.5, (1.67605, 57.5)),
    (99.143, 5.0, None),  # 5
    (-90.277, 1.5, (1.95906, 17.5)),
    (514.789, 5.0, None),
    (22960.745, 5.0, (1.79759, 42.8)),
    (-63.988, 5.0, None),
    (-32.071, 2.0, (1.70638, 29.4)),  # 10
    (157.991, 9.75, (1.59616, 63.7)),
    (-33.862, 25.84, None),
    (0.0, 1.0, None),  # 13: stop
    (41.562, 11.81, (1.72916, 54.7)),
    (-95.765, 0.1, None),  # 15
    (40.619, 5.1, (1.95906, 17.5)),
    (114.67, 1.5, (1.99879, 25.9)),
    (30.0, 15.86, None),
    (-25.852, 2.84, (1.79684, 20.3)),
    (-91.273, 0.1, None),  # 20
    (173.979, 7.0, (1.72916, 54.7)),
    (-25.987, 1.0, None),
    (-178.318, 2.5, (1.69931, 56.2)),
    (-59.74, 1.0, None),
    (-58.367, 3.31, (1.43905, 91.6)),  # 25
    (-32.197, 0.05, None),
    (-82.503, 1.5, (2.0008, 26.7)),
    (100.837, 2.5, None),
    (106.587, 1.5, (1.92446, 32.5)),
    (50.959, 14.11, None),  # 30
    (0.0, 1.6, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.03552e-07, -1.30963e-09, -1.62727e-12, 6.39993e-16),
    18: (0.0, 3.58432e-06, 4.49747e-09, 1.82768e-11, 0.0),
    21: (0.0, -1.74935e-06, 1.0169e-08, 0.0, 0.0),
    22: (0.0, 1.11204e-05, -5.64019e-09, 4.10298e-11, 0.0),
    27: (0.906819, -9.33448e-06, -1.57371e-08, -1.04393e-11, 0.0),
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
