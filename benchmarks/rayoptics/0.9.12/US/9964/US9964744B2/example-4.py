"""US9964744B2/example-4: zoom lens, 10 elements, 12.189 to 48.995 mm, f/3.52 to 6.39. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20
    1: (12.189, 3.518, 45.65, 24.2, 1.438, 7.757, 13.515044),
    2: (24.458, 4.633, None, 9.114, 5.565, 14.961, 13.515145),
    3: (48.995, 6.392, None, 0.4, 14.333, 21.964, 13.517878),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.9379e-04, 1.0647e-05, -1.6978e-07, 1.45e-09, -5.15e-12),
    4: (0.0, -4.5183e-04, 1.1467e-05, -1.9507e-07, 1.7598e-09, -6.6344e-12),
    8: (0.0, -7.5e-06, 4.4e-07, -3.4902e-09, 3.0475e-11, 0.0),
    10: (0.0, 6.1702e-05, 6.0143e-07, -1.0191e-08, 8.6614e-11, 0.0),
    17: (0.0, 1.4476e-04, -8.0102e-06, 3.2317e-07, -4.3184e-09, 0.0),
    18: (0.0, 2.0586e-04, -7.8912e-06, 2.3579e-07, -2.1593e-09, 0.0),
    19: (0.0, -6.2356e-05, 8.0243e-07, -2.9536e-09, -2.1108e-12, 0.0),
    20: (0.0, -5.2173e-05, 5.386e-07, -2.4108e-10, -1.0254e-11, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.848, 0.8, (1.883, 40.8)),  # 1
        (11.14, 5.015, None),
        (1984.401, 1.0, (1.62263, 58.16)),
        (16.34, 0.7, None),
        (21.277, 2.585, (1.84666, 23.78)),  # 5
        (97.119, d6, None),
        (0.0, 0.0, None),
        (13.066, 2.415, (1.8208, 42.71)),
        (500.0, 0.4, (1.80518, 25.42)),
        (156.306, 1.285, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (25.322, 1.055, (1.8, 29.84)),
        (7.246, 3.754, (1.497, 81.54)),
        (-21.771, 0.25, None),
        (66.44, 1.0, (1.497, 81.54)),  # 15
        (48.9, d16, None),
        (505.239, 1.0, (1.61881, 63.85)),
        (13.517, d18, None),
        (-157.716, 3.653, (1.72903, 54.04)),
        (-23.343, d20, None),  # 20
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
