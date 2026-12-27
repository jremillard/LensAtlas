"""US8873145B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4901, 3.64071, 40.0415, 19.891, 2.0851, 6.0209, 14.198921),
    2: (24.2342, 5.61622, None, 7.8964, 6.2368, 7.4374, 14.198834),
    3: (40.531, 5.82508, None, 0.6, 12.9483, 9.2111, 14.198546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.63595e-05, -3.19787e-06, 4.09143e-08, -3.1391e-10),
    4: (0.0, 3.22844e-05, -3.20115e-06, 3.85913e-08, -2.66774e-10),
    7: (0.0, -3.92339e-05, 1.22973e-06, -5.24235e-08, 7.16376e-10),
    8: (0.0, 4.09613e-05, 1.03157e-06, -5.09944e-08, 7.51159e-10),
    15: (0.0, 1e-04, -6.27981e-06, 8.88161e-08, 7.45405e-10),
    16: (0.0, 1.2271e-04, -6.14051e-06, 6.01927e-08, 6.95254e-10),
    17: (0.0, -2.41617e-05, 4.98444e-07, -1.27894e-09, -2.92241e-11),
    18: (0.0, -3.55426e-05, 1.6071e-07, 4.10201e-09, -5.32485e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.9529, 0.75, (1.91082, 35.2)),  # 1
        (9.6834, 5.3616, None),
        (-20.9175, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (30.8592, 1.4006, (1.94595, 18)),  # 5
        (108.7375, d6, None),
        (12.2206, 2.0867, (1.772, 50)),
        (-175.2392, 1.0, None),
        (0.0, 2.1802, None),  # 9: stop
        (42.7772, 0.888, (1.8061, 33.3)),  # 10
        (7.0441, 2.6343, (1.497, 81.6)),
        (-27.7411, 1.5, None),
        (42.8322, 1.2624, (1.53172, 48.8)),
        (-187.4151, d14, None),
        (-170.8243, 0.3, (1.81, 41)),  # 15
        (13.2541, d16, None),
        (46.4947, 3.359, (1.81, 41)),
        (-48.2446, d18, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
