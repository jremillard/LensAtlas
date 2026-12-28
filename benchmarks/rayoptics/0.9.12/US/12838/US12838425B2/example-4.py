"""US12838425B2/example-4: camera lens, 13 elements, 48.61 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 48.61 / 1.44
HALF_FIELD = 23.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-77.699, 1.1, (1.72047, 34.7)),  # 1
    (65.828, 6.03, None),
    (717.957, 1.5, (1.77047, 29.7)),
    (33.249, 13.6, (1.76385, 48.5)),
    (-117.421, 0.21, None),  # 5
    (54.033, 7.93, (2.00069, 25.5)),
    (-320.908, 3.37, None),
    (99.154, 1.3, (1.65412, 39.7)),
    (58.728, 14.26, None),
    (0.0, 12.72, None),  # 10: stop
    (-28.46, 5.37, (1.497, 81.5)),
    (-21.8, 1.0, (1.85478, 24.8)),
    (-125.854, 0.1, None),
    (53.605, 8.84, (1.497, 81.5)),
    (-43.06, 3.29, None),  # 15
    (131.304, 6.95, (1.804, 46.5)),
    (-47.702, 2.01, None),
    (68.927, 8.62, (1.83481, 42.7)),
    (-36.506, 1.25, (1.74951, 35.3)),
    (30.422, 7.72, None),  # 20
    (-46.017, 1.2, (1.6134, 44.3)),
    (38.811, 5.73, (1.92286, 20.9)),
    (-5026.441, 13.98, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -5.58992e-06, -5.81792e-10, 2.77849e-12, -3.56043e-15, 8.7491e-17),
    17: (0.0, 2.98915e-06, -2.19539e-09, 1.86567e-11, -5.02691e-14, 1.50963e-16),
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
# From surface 23, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
