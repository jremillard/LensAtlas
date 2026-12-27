"""US8896941B2/table-1: camera lens, 8 elements, 36.01 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 36.01 / 1.85
HALF_FIELD = 21.885

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (132.7002, 1.4, (1.58913, 61.18)),  # 1
    (25.8526, 9.59, None),
    (29.7335, 5.09, (1.7725, 49.61)),
    (-801.6732, 0.1, None),
    (20.3542, 4.65, (1.834, 37.17)),  # 5
    (15.3218, 5.97, None),
    (0.0, 11.2452, None),  # 7: stop
    (-15.0395, 1.5, (1.84666, 23.78)),
    (-662.9579, 4.5, (1.804, 46.58)),
    (-27.5128, 0.69, None),  # 10
    (-100.0, 0.05, (1.55389, 38.09)),
    (-100.0, 4.39, (1.804, 46.58)),
    (-29.228, 0.1, None),
    (-289.2477, 3.73, (1.804, 46.58)),
    (-38.0644, 37.0, None),  # 15
    (0.0, 1.5, (1.51633, 64.15)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -8.7071e-06, 5.0224e-09, -4.5994e-12),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
