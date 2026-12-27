"""US9753250B2/example-5: camera lens, 12 elements, 14.66 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 14.66 / 2.04
HALF_FIELD = 39.985

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4533.348, 0.8, (1.51633, 64.14)),  # 1
    (8.07, 6.89, None),
    (65.534, 2.32, (1.90366, 31.32)),
    (-22.083, 1.27, None),
    (-16.836, 0.51, (1.84666, 23.78)),  # 5
    (43530.778, 0.0, (1.56384, 60.67)),
    (43530.778, 1.61, (1.60738, 56.81)),
    (-111.869, 0.36, None),
    (22.373, 3.6, (1.58313, 59.38)),
    (-12.096, 0.52, None),  # 10
    (0.0, 2.5, None),  # 11: stop
    (-102.66, 0.4, (1.51633, 64.14)),
    (12.65, 3.6, None),
    (20.26, 2.8, (1.58913, 61.14)),
    (-48.46, 1.02, None),  # 15
    (1349.848, 3.0, (1.883, 40.76)),
    (-10.987, 0.0, (1.56384, 60.67)),
    (-10.987, 0.5, (1.72151, 29.23)),
    (27.243, 1.83, None),
    (-376.384, 1.47, (1.7432, 49.34)),  # 20
    (-32.701, 9.18, None),
    (0.0, 0.65, (1.51633, 64.14)),
    (0.0, 0.85, None),
    (0.0, 1.9, (1.5231, 54.49)),
    (0.0, 0.76, (1.513, 64.12)),  # 25
    (0.0, 0.45, None),
    (0.0, 0.8, (1.507, 63.38)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -7.10709e-05, -2.19061e-07, 0.0),
    10: (0.0, 5.3401e-05, 0.0, 0.0),
    20: (0.0, -1.26358e-04, -2.30931e-08, -1.03751e-08),
    21: (0.0, -5.17782e-05, -3.61816e-07, 0.0),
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
