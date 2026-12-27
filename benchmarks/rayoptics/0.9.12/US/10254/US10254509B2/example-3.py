"""US10254509B2/example-3: camera lens, 14 elements, 17.68 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 17.68 / 1.48
HALF_FIELD = 31.235

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.998, 1.03, (1.48749, 70.23)),  # 1
    (11.895, 5.12, None),
    (163.222, 1.03, (1.437, 95.1)),
    (16.195, 1.8, None),
    (77.676, 2.14, (1.92119, 23.96)),  # 5
    (-42.46, 0.77, (1.59282, 68.63)),
    (-74.286, 4.87, None),
    (-17.253, 0.77, (1.85478, 24.8)),
    (72.825, 0.1, None),
    (23.805, 5.27, (1.864, 40.58)),  # 10
    (-19.36, 5.73, None),
    (0.0, 0.77, None),  # 12: stop
    (95.001, 4.54, (1.497, 81.61)),
    (-12.136, 0.77, (1.85478, 24.8)),
    (52.81, 2.2, None),  # 15
    (-30.093, 3.03, (1.94595, 17.98)),
    (-16.455, 2.16, None),
    (16.732, 6.22, (1.53071, 55.69)),
    (-31.667, 1.03, None),
    (-60.227, 1.62, (1.437, 95.1)),  # 20
    (-23.596, 0.1, None),
    (16.231, 0.77, (1.85478, 24.8)),
    (10.709, 6.19, None),
    (-14.673, 0.77, (1.63493, 23.9)),
    (-105.042, 0.1, None),  # 25
    (29.981, 2.17, (1.92119, 23.96)),
    (202.084, 6.68, None),
    (0.0, 1.29, (1.51633, 64.14)),
    (0.0, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -8.34093e-05, -6.20387e-08, -4.23301e-10),
    10: (0.0, -7.0487e-05, 1.40262e-07, -1.76556e-10),
    18: (0.0, -4.55007e-05, -1.11937e-07, -4.02141e-11),
    19: (0.0, -6.38745e-06, -1.48035e-07, 4.93907e-10),
    20: (0.0, 1.36359e-06, -1.67564e-07, -6.88791e-10),
    21: (0.0, 1.42209e-07, 1.80304e-07, -1.51942e-09),
    24: (0.0, -6.55334e-05, 1.8134e-07, -2.73155e-09),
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
