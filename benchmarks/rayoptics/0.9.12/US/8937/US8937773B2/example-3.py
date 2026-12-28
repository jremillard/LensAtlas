"""US8937773B2/example-3: wide-angle lens, 13 elements, 1 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1 / 2.41
HALF_FIELD = 61.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1325.554, 0.6212, (1.491, 57.58)),  # 1
    (7.4289, 3.7707, None),
    (13.1957, 0.4162, (1.72342, 37.95)),
    (4.0341, 1.4244, None),
    (7.3256, 0.3308, (1.744, 44.78)),  # 5
    (2.8139, 1.657, None),
    (-8.8437, 0.7765, (1.62041, 60.29)),
    (5.1102, 1.7161, None),
    (11.1191, 1.2424, (1.8061, 33.27)),
    (0.0, 0.1009, None),  # 10
    (14.5924, 1.2424, (1.59551, 39.24)),
    (-8.3081, 1.006, None),
    (3.6808, 1.5189, (1.56732, 42.82)),
    (-5.6102, 0.1864, (1.7725, 49.6)),
    (1.8069, 0.0084, None),  # 15
    (1.8255, 1.2284, (1.61293, 37)),
    (-4.6624, 0.0077, None),
    (-4.449, 0.3106, (1.90366, 31.32)),
    (6.4653, 0.0699, None),
    (2.7234, 0.8138, (1.58313, 59.46)),  # 20
    (-3.5848, 0.0761, None),
    (-35.0929, 0.9318, (1.80518, 25.42)),
    (2.3992, 0.0062, None),  # 23: stop
    (2.474, 0.9209, (1.48749, 70.23)),
    (-2.474, 3.5719, None),  # 25
    (0.0, 0.1631, (1.51633, 64.14)),
    (0.0, 0.1087, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-11.000009, 1.934011e-03, 2.0320427e-03, -3.0220332e-04, 2.267534e-06, 3.2123121e-06, -2.474699e-07, 4.1804611e-09, -2.2474383e-09, 5.2720664e-10, -2.891857e-11),
    2: (-6.2638545, 4.1369731e-03, 3.3634457e-04, 6.1041369e-04, -7.9183717e-05, -1.1271346e-05, 7.3177322e-07, 1.9903577e-07, -1.8215995e-08, 0.0, 0.0),
    20: (0.0, 0.0, -4.8692941e-03, 0.0, 9.2232103e-04, 0.0, 1.1796139e-03, 0.0, 1.5599362e-03, 0.0, 0.0),
    21: (0.0, 0.0, 1.7839421e-02, 0.0, 1.5506364e-03, 0.0, -1.1658453e-03, 0.0, 3.2966511e-03, 8.9934583e-10, -5.9375786e-11),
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
