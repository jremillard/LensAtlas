"""US7940478B2/example-1-2: camera lens, 5 elements, 14.26 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 14.26 / 2.88
HALF_FIELD = 31.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.8261, 0.9, (1.6779, 54.89)),  # 1
    (5.0108, 0.65, None),
    (7.0263, 1.85, (1.883, 40.76)),
    (23.3567, 0.7, None),
    (0.0, 1.4, None),  # 5
    (0.0, 1.8508, None),  # 6: stop
    (0.0, 1.0, None),
    (-5.0661, 0.9, (1.8081, 22.76)),
    (-14.631, 2.7, (1.755, 52.32)),
    (-6.3977, 0.2, None),  # 10
    (23.5294, 2.7, (1.58913, 61.16)),
    (-21.4493, 10.1792, None),
    (0.0, 1.0, (1.51633, 64.14)),
    (0.0, 1.5, None),
    (0.0, 1.87, (1.51633, 64.14)),  # 15
    (0.0, 0.4, None),
    (0.0, 0.7, (1.51633, 64.14)),
    (0.0, 0.506823, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8723, 4.8479e-04, 5.6078e-06, 1.1439e-07, 2.6889e-09),
    12: (-6.6807, 6.6823e-05, -6.856e-08, 2.3185e-08, -3.6236e-10),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
