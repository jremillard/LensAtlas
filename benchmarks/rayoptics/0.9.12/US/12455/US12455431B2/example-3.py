"""US12455431B2/example-3: wide-angle lens, 8 elements, 6.795 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 6.795 / 2.88
HALF_FIELD = 49.289

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.089, 0.4, (1.8061, 33.3)),  # 1
    (3.222, 2.8, None),
    (-7.163, 0.35, (1.51742, 52.2)),
    (6.932, 1.53, (1.95375, 32.3)),
    (-10.766, 0.81, None),  # 5
    (0.0, 0.96, None),  # 6: stop
    (9.525, 2.36, (1.4971, 81.6)),
    (-10.752, 0.11, None),
    (-10.304, 0.35, (1.80809, 22.8)),
    (10.304, 0.28, None),  # 10
    (7.838, 1.66, (1.85135, 40.1)),
    (-9.229, 1.81, None),
    (-37.501, 0.4, (1.80809, 22.8)),
    (15.368, 2.24, None),
    (27.898, 2.41, (1.6355, 23.9)),  # 15
    (-42.069, 0.5, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.71, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 1.2, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -2.51395e-03, 2.21434e-04, -1.51537e-04, 2.79256e-05, -2.99479e-06, 0.0),
    8: (0.0, -1.50953e-02, 1.69573e-03, -1.22171e-04, 0.0, 0.0, 0.0),
    11: (0.0, -7.10328e-03, 5.30705e-04, -1.37005e-05, -3.50415e-07, 0.0, 0.0),
    12: (0.0, 8.78035e-04, -2.63596e-04, 3.43946e-05, -1.28653e-06, 0.0, 0.0),
    15: (0.0, 1.69451e-03, -1.75727e-04, 9.58955e-06, -2.69538e-07, 3.89994e-09, -2.32853e-11),
    16: (0.0, 2.18456e-03, -1.87718e-04, 6.93398e-06, -1.15675e-07, 7.1819e-10, 0.0),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
