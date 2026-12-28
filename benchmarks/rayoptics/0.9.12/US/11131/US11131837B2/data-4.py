"""US11131837B2/data-4: zoom lens, 15 elements, 14.2 to 27.16 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d7, d8, d10, d22, d26
    1: (14.2, 2.88, 56.72, 32.72, 10.22, 1.28, 2.0, 6.16),
    2: (19.79, 2.88, 47.55, 17.39, 2.81, 1.98, 1.13, 15.38),
    3: (27.16, 2.88, 38.54, 1.0, 1.0, 4.07, 1.2, 24.82),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, -1.27181e-04, -2.27715e-05, 1.04776e-06, -4.31789e-08, 2.9013e-09, -1.31075e-10, 2.06942e-12, 1.14627e-13, -7.73486e-15, 1.42638e-16, 2.44229e-18, -1.55711e-19, 2.63161e-21, -1.57914e-23),
    2: (-0.787879, -1.25923e-04, -1.94262e-05, 1.30577e-06, -8.43351e-08, 6.54945e-10, -2.36599e-10, 5.39613e-11, -4.67436e-12, 1.99143e-13, -1.04943e-15, -3.27211e-16, 1.59155e-17, -2.87372e-19, 1.1271e-21),
    3: (-1834.21, 0.0, -1.60103e-05, 0.0, -5.24376e-09, 0.0, 1.356e-10, 0.0, -1.22945e-13, 0.0, -3.08873e-16, 0.0, 4.63162e-19, 0.0, -7.58375e-23),
    4: (12.6525, 0.0, -1.46494e-05, 0.0, 5.14574e-09, 0.0, 1.87595e-10, 0.0, -4.64297e-13, 0.0, 4.02323e-16, 0.0, 4.45676e-19, 0.0, -1.48768e-21),
    9: (0.771276, 0.0, -4.8966e-06, 0.0, -3.18179e-09, 0.0, -3.62361e-11, 0.0, 5.99457e-13, 0.0, -2.51883e-15, 0.0, 0.0, 0.0, 0.0),
    15: (2.47421, 0.0, -1.2102e-05, 0.0, -3.30893e-08, 0.0, -2.95248e-10, 0.0, 1.3409e-12, 0.0, -1.00697e-14, 0.0, 0.0, 0.0, 0.0),
    25: (-10.9865, 0.0, -4.43982e-05, 0.0, 6.73788e-08, 0.0, -9.03372e-10, 0.0, 6.94219e-12, 0.0, -3.25138e-14, 0.0, 0.0, 0.0, 0.0),
    26: (-0.365502, 0.0, -9.71542e-06, 0.0, 5.25492e-08, 0.0, -3.91028e-10, 0.0, 2.21976e-12, 0.0, -1.0499e-14, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d8, d10, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.622, 2.7, (1.618, 63.3)),  # 1
        (13.581, 18.21, None),
        (-451.093, 2.0, (2.001, 29.1)),
        (77.748, 6.87, None),
        (-57.857, 1.7, (1.53996, 59.5)),  # 5
        (37.176, 11.46, (1.90067, 38.5)),
        (-77.232, d7, None),
        (0.0, d8, None),
        (41.052, 3.0, (1.816, 46.6)),
        (80.302, d10, None),  # 10
        (0.0, 4.32, None),  # 11: stop
        (396.989, 1.5, (1.762, 40.1)),
        (23.504, 4.55, (1.497, 81.5)),
        (404.994, 0.2, None),
        (27.511, 5.75, (1.497, 81.5)),  # 15
        (-93.934, 0.98, None),
        (36.102, 3.94, (2.00069, 25.5)),
        (-149.333, 1.0, (1.65412, 39.7)),
        (20.309, 2.16, None),
        (27.16, 9.5, (1.497, 81.5)),  # 20
        (-16.306, 1.0, (1.89286, 20.4)),
        (-46.1, d22, None),
        (-48.216, 2.73, (1.95906, 17.5)),
        (-24.403, 0.22, None),
        (-75.469, 0.8, (1.9515, 29.8)),  # 25
        (31.192, d26, None),
        (175.836, 8.33, (1.64, 60.1)),
        (-45.547, 13.47, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
