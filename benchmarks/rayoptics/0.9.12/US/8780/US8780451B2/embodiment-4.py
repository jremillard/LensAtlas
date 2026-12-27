"""US8780451B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
    1: (14.4901, 3.64019, 40.039, 19.8761, 2.0672, 6.0236, 14.198554),
    2: (24.234, 5.61748, None, 7.8944, 6.2175, 7.449, 14.198077),
    3: (40.5302, 5.82496, None, 0.6, 12.935, 9.2094, 14.197076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.69222e-05, -3.15767e-06, 3.88535e-08, -2.93421e-10),
    4: (0.0, 3.22844e-05, -3.16521e-06, 3.6583e-08, -2.45708e-10),
    7: (0.0, -3.89924e-05, 1.235e-06, -5.24843e-08, 7.15332e-10),
    8: (0.0, 4.14186e-05, 1.03201e-06, -5.09447e-08, 7.48549e-10),
    15: (0.0, 1e-04, -6.51647e-06, 1.03955e-07, 3.85551e-10),
    16: (0.0, 1.23214e-04, -6.41298e-06, 7.58562e-08, 3.50682e-10),
    17: (0.0, -2.33445e-05, 4.80516e-07, -1.02686e-09, -3.03671e-11),
    18: (0.0, -3.49005e-05, 1.41732e-07, 4.37798e-09, -5.44451e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.7897, 0.75, (1.91082, 35.2)),  # 1
        (9.6647, 5.3818, None),
        (-20.8513, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (31.058, 1.3955, (1.94595, 18)),  # 5
        (110.6473, d6, None),
        (12.2387, 2.0855, (1.772, 50)),
        (-173.8533, 1.0, None),
        (0.0, 2.1744, None),  # 9: stop
        (42.5615, 0.9131, (1.8061, 33.3)),  # 10
        (7.0499, 2.6361, (1.497, 81.6)),
        (-27.37, 1.5, None),
        (43.1942, 1.2558, (1.53172, 48.8)),
        (-206.1252, d14, None),
        (-175.9743, 0.3, (1.81, 41)),  # 15
        (13.2386, d16, None),
        (46.6687, 3.3607, (1.81, 41)),
        (-48.0451, d18, None),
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
