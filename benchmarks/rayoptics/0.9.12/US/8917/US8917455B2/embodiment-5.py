"""US8917455B2/embodiment-5: miniature camera lens, 7 elements, 3.754 mm, f/3.2. RayOptics 0.9.12.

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
EPD = 3.754 / 3.2
HALF_FIELD = 41.4495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.5181, 0.4, (1.9027, 31)),  # 1
    (2.6859, 0.5841, None),
    (3.9263, 0.7023, (2.10223, 16.77)),
    (6.3251, 3.975, None),
    (2.3656, 0.8877, (1.59201, 67.02)),  # 5
    (-19.9615, 0.2, None),
    (0.0, 0.0, None),  # 7: stop
    (5.6753, 0.6799, (1.85135, 40.1)),
    (-8.0095, 0.5194, (1.82114, 24.06)),
    (5.2122, 1.006, None),  # 10
    (-4.755, 0.4439, (1.77377, 47.17)),
    (241.8954, 1.661, None),
    (-17.7526, 1.002, (1.58347, 30.25)),
    (-5.0153, 0.2387, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 15
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-204.602, 6.38593e-03, -1.31082e-03, 6.42265e-05),
    2: (0.14, -4.48908e-03, 3.35561e-03, -7.34479e-04),
    3: (-8.01, -3.58577e-03, 2.02086e-03, -1.85601e-04),
    4: (-27.131, -5.26129e-03, 7.068e-04, -5.83212e-05),
    5: (-1.224, -2.34964e-04, 1.88499e-08, 3.10798e-04),
    6: (-178.856, -8.86247e-03, 7.81377e-03, -1.534e-03),
    8: (6.12, 6.42116e-03, 8.899e-03, -2.09052e-03),
    10: (-38.05, 7.18749e-02, -5.04696e-03, 1.13516e-02),
    11: (-3.616, 4.31319e-03, -1.04263e-03, -3.5336e-03),
    12: (-1640587.993, 1.96904e-02, -4.81382e-03, -6.24215e-04),
    13: (-5.864, 5.12076e-03, -1.13861e-03, 9.49549e-05),
    14: (-2.353, 1.15022e-02, -2.74683e-03, 1.78418e-04),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
