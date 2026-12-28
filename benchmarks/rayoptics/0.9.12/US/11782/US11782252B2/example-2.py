"""US11782252B2/example-2: camera lens, 12 elements, 23.828 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 23.828 / 1.85
HALF_FIELD = 42.236

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.302, 2.3, (1.72916, 54.7)),  # 1
    (18.837, 9.46, None),
    (192.069, 2.0, (1.58313, 59.4)),
    (21.648, 5.37, None),
    (32.26, 4.74, (2.0033, 28.3)),  # 5
    (181.053, 8.36, None),
    (-27.832, 1.15, (1.57501, 41.5)),
    (81.052, 1.8, None),
    (49.059, 4.46, (1.95375, 32.3)),
    (-59.546, 4.95, None),  # 10
    (0.0, 1.3, None),  # 11: stop
    (44.003, 6.61, (1.497, 81.5)),
    (-21.435, 1.2, (2.00272, 19.3)),
    (-625.448, 6.95, None),
    (26.657, 5.64, (1.55032, 75.5)),  # 15
    (-84.498, 3.44, None),
    (33.612, 3.19, (1.95906, 17.5)),
    (86.792, 3.67, None),
    (-239.189, 1.3, (1.59551, 39.2)),
    (43.753, 4.63, None),  # 20
    (-148.322, 1.7, (1.88202, 37.2)),
    (151.19, 0.2, None),
    (31.79, 4.33, (1.497, 81.5)),
    (68.006, 14.04, None),
    (0.0, 1.0, (1.51633, 64.1)),  # 25
    (0.0, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.07061e-06, -3.8909e-08, 1.23138e-10, -1.78838e-13),
    4: (0.0, -1.21348e-05, -8.46786e-08, 1.65727e-10, -4.40418e-13),
    21: (0.0, -9.91373e-05, 3.85534e-07, -1.00779e-09, 0.0),
    22: (0.0, -5.18193e-05, 4.65235e-07, -8.75909e-10, 0.0),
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
