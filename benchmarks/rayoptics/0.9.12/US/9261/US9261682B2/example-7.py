"""US9261682B2/example-7: camera lens, 15 elements, 40.8 mm, f/2.88. RayOptics 0.9.12.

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
HALF_FIELD = 14.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (69.4893, 6.86, (1.48749, 70.23)),  # 1
    (565.7563, 0.15, None),
    (49.6451, 2.0, (1.90366, 31.32)),
    (35.4454, 1.84, None),
    (35.6044, 10.25, (1.43875, 94.93)),  # 5
    (1710.8247, 1.0, None),
    (120.4454, 5.55, (1.91082, 35.25)),
    (-44.7712, 1.6, (1.734, 51.47)),
    (21.0744, 3.07, (1.92286, 20.88)),
    (29.6069, 4.91, None),  # 10
    (-36.2415, 1.5, (1.834, 37.16)),
    (86.6417, 38.494, None),
    (0.0, 1.25, None),  # 13: stop
    (27.7712, 4.35, (1.744, 44.78)),
    (223.0077, 1.1, None),  # 15
    (22.9349, 3.89, (1.43875, 94.93)),
    (57.3117, 1.4, (1.90366, 31.32)),
    (17.2397, 4.25, (1.497, 81.54)),
    (62.1173, 0.15, None),
    (20.4824, 4.28, (1.59201, 67.02)),  # 20
    (-106.2208, 1.826, None),
    (-125.2693, 1.2, (1.72903, 54.04)),
    (16.2033, 6.757, None),
    (87.2011, 1.2, (1.78472, 25.68)),
    (41.6649, 4.804, None),  # 25
    (77.937, 4.43, (1.834, 37.16)),
    (-42.7999, 30.335, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (1.2982, -3.2411e-05, -4.4282e-08, -8.3773e-10, 5.0168e-12),
    21: (0.0, 2.4624e-05, 6.0342e-08, -7.2514e-10, 9.1331e-12),
    22: (0.0, -3.2217e-05, 9.1917e-07, -1.2951e-08, 7.1111e-11),
    23: (-1.6218, -2.7136e-06, 1.0068e-06, -1.6727e-08, 1.0766e-10),
    27: (1.0102, -7.9365e-07, -1.8224e-09, 0.0, 0.0),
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
