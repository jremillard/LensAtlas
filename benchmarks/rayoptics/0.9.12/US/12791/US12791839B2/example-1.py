"""US12791839B2/example-1: wide-angle lens, 5 elements, 21.4 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 21.4 / 5.6
HALF_FIELD = 45.367

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.738, 0.75, (1.881, 40.1)),  # 1
    (9.062, 1.16, None),
    (0.0, 1.01, None),  # 3: stop
    (-7.257, 0.4, (1.80809, 22.8)),
    (-21.613, 0.1, None),  # 5
    (150.19, 2.39, (1.7725, 49.6)),
    (-10.27, 0.4, None),
    (49.181, 1.61, (1.881, 40.1)),
    (-38.91, 4.69, None),
    (-9.168, 1.3, (1.535, 55.7)),  # 10
    (-31.991, 12.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.41101e-04, -1.45607e-06, 6.00534e-08),
    11: (0.0, -1.19673e-04, 3.67228e-06, -1.93542e-08),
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
