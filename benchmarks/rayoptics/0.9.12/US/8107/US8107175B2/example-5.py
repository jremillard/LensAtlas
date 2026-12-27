"""US8107175B2/example-5: camera lens, 5 elements, 18.706 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 18.706 / 2.82
HALF_FIELD = 38.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.7878, 1.5, (1.59201, 67.02)),  # 1
    (8.4332, 14.4, None),
    (16.3282, 3.5, (1.7725, 49.61)),
    (-183.2536, 4.0, None),
    (0.0, 2.7, None),  # 5: stop
    (-53.2817, 1.0, (1.69895, 30.13)),
    (11.2489, 3.5, (1.58913, 61.25)),
    (-20.4074, 7.05068, None),
    (81.0967, 1.93, (1.6968, 55.53)),
    (884.9269, 18.57967, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7965, 3.0521e-04, -1.6028e-08, 2.1372e-09, 6.3446e-11),
    8: (0.0, 1.0364e-04, 1.3331e-07, 1.325e-08, 6.1729e-11),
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
