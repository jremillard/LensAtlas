"""US9541746B2/example-3: camera lens, 13 elements, 35.32 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 35.32 / 1.45
HALF_FIELD = 31.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (313.955, 2.5, (1.60311, 60.6)),  # 1
    (32.83, 9.62, None),
    (-126.074, 4.9, (1.80809, 22.8)),
    (-48.795, 7.36, None),
    (-31.756, 1.9, (1.84666, 23.9)),  # 5
    (146.052, 3.17, (1.90366, 31.3)),
    (-165.231, 0.2, None),
    (555.263, 4.88, (1.804, 46.6)),
    (-55.357, 0.2, None),
    (72.569, 8.04, (1.59282, 68.6)),  # 10
    (-41.887, 0.99, None),
    (104.844, 3.25, (1.80809, 22.8)),
    (-163.599, 1.5, (1.7725, 49.6)),
    (36.729, 12.59, None),
    (0.0, 0.8, None),  # 15: stop
    (88.618, 4.86, (1.883, 40.8)),
    (-66.425, 0.2, None),
    (-325.097, 1.3, (1.51742, 52.4)),
    (26.877, 8.06, None),
    (-19.484, 1.5, (1.80809, 22.8)),  # 20
    (129.08, 5.69, (1.804, 46.6)),
    (-34.326, 0.15, None),
    (-9537.864, 6.31, (1.854, 40.4)),
    (-30.333, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -5.36445e-06, -4.17964e-09, 1.64736e-11, -4.52672e-14, 3.32215e-17),
    14: (0.0, 1.66531e-06, 1.15469e-08, -9.85511e-11, 4.2039e-13, -6.27804e-16),
    24: (0.0, 4.43873e-06, -4.79289e-09, 3.43315e-11, -8.03719e-14, 7.93139e-17),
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
