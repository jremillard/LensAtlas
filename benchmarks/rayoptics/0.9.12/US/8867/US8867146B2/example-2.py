"""US8867146B2/example-2: camera lens, 5 elements, 36.05 mm, f/2.92. RayOptics 0.9.12.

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
EPD = 36.05 / 2.92
HALF_FIELD = 31.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.846, 2.2, (1.6779, 54.89)),  # 1
    (12.504, 2.0, None),
    (18.8091, 2.3, (1.883, 40.76)),
    (58.5951, 0.7, None),
    (0.0, 3.3, None),  # 5
    (0.0, 4.0805, None),  # 6: stop
    (0.0, 3.25, None),
    (-11.661, 1.95, (1.8081, 22.76)),
    (-28.139, 5.35, (1.755, 52.32)),
    (-14.0532, 0.2, None),  # 10
    (96.6797, 4.6, (1.59319, 67.05)),
    (-45.3228, 38.2938, None),
    (0.0, 2.0, (1.5168, 64.12)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.065, 0.0, 0.0, 0.0, 0.0),
    2: (0.8211, -5.9269e-05, -9.5098e-07, 9.7775e-09, -2.2897e-10),
    12: (6.1423, 1.9195e-05, 9.0461e-09, 1.4126e-10, -5.3447e-14),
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
# From surface 12, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
