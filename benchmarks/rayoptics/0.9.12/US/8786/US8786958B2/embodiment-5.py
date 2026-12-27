"""US8786958B2/embodiment-5: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
    1: (14.4901, 3.64067, 40.3603, 21.4201, 2.0147, 5.7042, 14.198511),
    2: (24.234, 5.61713, None, 8.256, 6.2365, 6.6412, 14.197946),
    3: (40.53, 5.82427, None, 0.6, 12.6188, 9.1835, 14.196707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.33157e-05, -2.79073e-06, 3.72462e-08, -3.06047e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.74529e-06, 3.20863e-08, -2.45826e-10, 0.0, 0.0),
    7: (0.0, -3.59794e-05, 1.1575e-06, -5.04598e-08, 6.27816e-10, 0.0, 0.0),
    8: (0.0, 3.61308e-05, 8.56856e-07, -4.4502e-08, 5.94417e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.2819e-06, 1.4861e-07, 6.18095e-10, 0.0, 0.0),
    16: (0.0, 1.01967e-04, -6.31513e-06, 8.61795e-08, 1.00261e-09, 0.0, 0.0),
    17: (0.0, -5.84835e-05, 1.04307e-06, -1.21759e-08, 1.33404e-10, -1.39644e-12, 4.67445e-15),
    18: (0.0, -6.36928e-05, 5.52209e-07, -2.997e-09, 6.75449e-11, -1.1853e-12, 4.26784e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.0981, 0.8, (1.91082, 35.2)),  # 1
        (9.8272, 5.7618, None),
        (-23.4974, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.7113, 1.4513, (1.94595, 18)),  # 5
        (85.2862, d6, None),
        (12.4255, 2.0568, (1.772, 50)),
        (-235.6479, 1.0, None),
        (0.0, 2.2285, None),  # 9: stop
        (38.9274, 1.2812, (1.8061, 33.3)),  # 10
        (6.9431, 2.5691, (1.497, 81.6)),
        (-30.5564, 1.5, None),
        (48.3262, 1.2456, (1.53172, 48.8)),
        (-147.4925, d14, None),
        (-92.5169, 0.3, (1.81, 41)),  # 15
        (14.2117, d16, None),
        (32.8859, 3.3866, (1.81, 41)),
        (-82.4354, d18, None),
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
