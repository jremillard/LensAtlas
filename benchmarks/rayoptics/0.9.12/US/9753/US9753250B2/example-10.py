"""US9753250B2/example-10: camera lens, 12 elements, 27.72 mm, f/2.03. RayOptics 0.9.12.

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
EPD = 27.72 / 2.03
HALF_FIELD = 40.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-229.404, 1.5, (1.51633, 64.14)),  # 1
    (17.058, 10.63, None),
    (61.186, 4.5, (1.90366, 31.32)),
    (-51.235, 2.45, None),
    (-31.742, 0.98, (1.84666, 23.78)),  # 5
    (124.145, 0.01, (1.56384, 60.67)),
    (124.145, 3.12, (1.60738, 56.81)),
    (-109.204, 0.7, None),
    (32.689, 6.4, (1.58313, 59.38)),
    (-26.758, 1.0, None),  # 10
    (0.0, 3.5, None),  # 11: stop
    (-108.968, 0.6, (1.51633, 64.14)),
    (21.119, 7.07, None),
    (27.361, 5.09, (1.58913, 61.14)),
    (-42.941, 1.98, None),  # 15
    (61.446, 4.38, (1.883, 40.76)),
    (-30.0, 0.01, (1.56384, 60.67)),
    (-30.0, 1.0, (1.72151, 29.23)),
    (34.461, 3.54, None),
    (-37.676, 1.5, (1.8061, 40.92)),  # 20
    (-80.455, 16.48, None),
    (0.0, 2.5, (1.51633, 64.14)),
    (0.0, 1.03, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.04649e-05, -7.31753e-09, 0.0, 0.0),
    10: (0.0, 7.07025e-06, 0.0, 0.0, 0.0),
    20: (0.0, 1.07315e-05, -1.19697e-07, 7.18235e-10, -4.44476e-12),
    21: (0.0, 3.97259e-05, -3.36777e-09, 0.0, 0.0),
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
