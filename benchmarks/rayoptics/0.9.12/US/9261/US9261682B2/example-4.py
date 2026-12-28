"""US9261682B2/example-4: camera lens, 15 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 40.8 / 2.88
HALF_FIELD = 14.835

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.3745, 6.7, (1.48749, 70.23)),  # 1
    (785.6394, 0.15, None),
    (48.6755, 2.3, (1.90366, 31.32)),
    (34.6475, 1.86, None),
    (34.8467, 9.88, (1.43875, 94.93)),  # 5
    (1099.201, 0.8, None),
    (127.356, 5.35, (1.91082, 35.25)),
    (-47.2895, 1.6, (1.734, 51.47)),
    (20.9985, 3.05, (1.92286, 20.88)),
    (29.4558, 5.31, None),  # 10
    (-37.3953, 1.5, (1.834, 37.16)),
    (84.4109, 38.742, None),
    (0.0, 1.25, None),  # 13: stop
    (24.9309, 4.5, (1.744, 44.78)),
    (129.7204, 0.15, None),  # 15
    (21.1517, 4.21, (1.43875, 94.93)),
    (58.6483, 1.4, (1.90366, 31.32)),
    (16.9308, 1.23, None),
    (17.1435, 4.54, (1.497, 81.54)),
    (96.2764, 0.15, None),  # 20
    (22.1865, 3.87, (1.59201, 67.02)),
    (-161.5787, 2.0, None),
    (-77.5338, 1.2, (1.72903, 54.04)),
    (15.3397, 5.824, None),
    (138.5435, 1.2, (1.74077, 27.79)),  # 25
    (59.4845, 4.044, None),
    (59.3614, 5.14, (1.70154, 41.24)),
    (-36.9207, 30.495, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),  # 30
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (1.2214, -3.5419e-05, -5.2461e-08, -6.2408e-10, 6.4572e-12),
    22: (0.0, 2.0286e-05, 5.8252e-08, -3.9011e-10, 8.5884e-12),
    23: (0.0, -2.7251e-05, 8.4374e-07, -1.2333e-08, 6.9429e-11),
    24: (-1.5489, -1.2515e-06, 8.8028e-07, -1.5441e-08, 1.015e-10),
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[27:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
