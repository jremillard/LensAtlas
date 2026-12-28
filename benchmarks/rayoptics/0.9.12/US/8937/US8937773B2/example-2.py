"""US8937773B2/example-2: wide-angle lens, 12 elements, 1 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1 / 2.42
HALF_FIELD = 61.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1325.9571, 0.6214, (1.491, 57.58)),  # 1
    (7.4311, 3.7842, None),
    (13.4516, 0.407, (1.72342, 37.95)),
    (4.0142, 1.3346, None),
    (6.5423, 0.2796, (1.744, 44.78)),  # 5
    (2.8754, 1.6544, None),
    (-10.6098, 0.2734, (1.62041, 60.29)),
    (5.1241, 2.3038, None),
    (9.9221, 2.3286, (1.8061, 33.27)),
    (-9.9221, 1.4399, None),  # 10
    (3.3276, 1.2366, (1.56732, 42.82)),
    (-5.3306, 0.1864, (1.7725, 49.6)),
    (1.8166, 0.0079, None),
    (1.8351, 1.1542, (1.60342, 38.03)),
    (-4.9676, 0.0079, None),  # 15
    (-4.7133, 0.3107, (1.90366, 31.32)),
    (6.1924, 0.0699, None),
    (2.7242, 0.814, (1.58313, 59.46)),
    (-3.5859, 0.0761, None),
    (-35.1036, 0.9321, (1.80518, 25.42)),  # 20
    (2.3999, 0.0062, None),  # 21: stop
    (2.4748, 0.9212, (1.48749, 70.23)),
    (-2.4748, 3.573, None),
    (0.0, 0.1631, (1.51633, 64.14)),
    (0.0, 0.1087, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-11.000009, 1.9328352e-03, 2.03019e-03, -3.01836e-04, 2.2640893e-06, 3.2064571e-06, -2.4694374e-07, 4.1703046e-09, -2.2412966e-09, 5.2560606e-10, -2.882201e-11),
    2: (-6.2638545, 4.1344581e-03, 3.3603791e-04, 6.0967174e-04, -7.9063426e-05, -1.1250802e-05, 7.3021737e-07, 1.9855221e-07, -1.8166215e-08, 0.0, 0.0),
    18: (0.0, 0.0, -4.8648545e-03, 0.0, 9.209199e-04, 0.0, 1.1771058e-03, 0.0, 1.5556732e-03, 0.0, 0.0),
    19: (0.0, 0.0, 1.7823156e-02, 0.0, 1.5482808e-03, 0.0, -1.1633665e-03, 0.0, 3.2876421e-03, 8.9661546e-10, -5.9177528e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
