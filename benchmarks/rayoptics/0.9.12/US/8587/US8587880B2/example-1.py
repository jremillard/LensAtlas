"""US8587880B2/example-1: camera lens, 8 elements, 23.72 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 23.72 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.787, 0.91, (1.74077, 27.8)),  # 1
    (10.216, 3.07, (1.883, 40.8)),
    (85.567, 0.9, None),
    (0.0, 5.01, None),  # 4: stop
    (-15.211, 1.7, (1.883, 40.8)),  # 5
    (-11.699, 0.3, None),
    (-10.059, 0.91, (1.5927, 35.3)),
    (13.211, 7.36, (1.883, 40.8)),
    (-18.976, 0.2, None),
    (47.945, 2.5, (1.56865, 58.6)),  # 10
    (89.234, 5.13, None),
    (-12.593, 1.1, (1.80809, 22.8)),
    (-45.06, 0.2, None),
    (46.628, 3.08, (1.883, 40.8)),
    (0.0, 2.8, None),  # 15
    (0.0, 2.33, (1.5168, 64.2)),
    (0.0, 1.19022, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.359265e-04, 3.7162356e-06, -6.5383916e-05, 1.2224508e-05, -6.7024023e-07, -7.0851318e-08, -1.4834043e-09, 4.694365e-10, 7.0944713e-11, 4.0056802e-12, -2.5358331e-13, -6.2786396e-14, -7.2519329e-15, -6.2665147e-16, -1.2454499e-16, 7.5045399e-18, 9.487108e-18, -7.9734604e-19),
    11: (-1.0, -3.6381176e-04, 1.5137686e-03, -1.4708597e-03, 6.8718645e-04, -1.7619011e-04, 2.2970993e-05, -1.2455617e-06, 1.7608222e-07, -6.3140576e-08, 5.2054679e-09, 6.6772864e-10, -9.4611209e-11, -3.2254692e-12, 5.9858623e-13, 2.3337864e-14, -1.1788037e-15, -3.5021994e-16, 1.8725398e-17),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
