"""US8611019B2/embodiment-4: zoom lens, 9 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. RayOptics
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
    1: (14.4899, 3.64004, 40.3526, 21.4239, 2.0144, 5.7092, 14.198211),
    2: (24.2336, 5.61613, None, 8.2687, 6.229, 6.6757, 14.197631),
    3: (40.5291, 5.82422, None, 0.6, 12.6219, 9.1861, 14.195518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.36274e-05, -2.97914e-06, 4.24574e-08, -3.45614e-10, 0.0, 0.0),
    4: (0.0, 3.22844e-05, -2.92524e-06, 3.72841e-08, -2.86615e-10, 0.0, 0.0),
    7: (0.0, -3.64171e-05, 1.17125e-06, -5.11644e-08, 6.47474e-10, 0.0, 0.0),
    8: (0.0, 3.56699e-05, 8.76431e-07, -4.54003e-08, 6.18027e-10, 0.0, 0.0),
    15: (0.0, 1e-04, -7.29148e-06, 1.52867e-07, 4.21601e-10, 0.0, 0.0),
    16: (0.0, 1.00598e-04, -6.20263e-06, 8.49849e-08, 9.0989e-10, 0.0, 0.0),
    17: (0.0, -5.89473e-05, 1.0336e-06, -1.20406e-08, 1.35577e-10, -1.40443e-12, 4.56988e-15),
    18: (0.0, -6.36352e-05, 5.31488e-07, -2.73313e-09, 6.85924e-11, -1.1868e-12, 4.16333e-15),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.1079, 0.8, (1.91082, 35.2)),  # 1
        (9.8307, 5.7642, None),
        (-23.4985, 0.45, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (29.9327, 1.4464, (1.94595, 18)),  # 5
        (87.0619, d6, None),
        (12.4244, 2.0556, (1.772, 50)),
        (-232.6356, 1.0, None),
        (0.0, 2.2283, None),  # 9: stop
        (39.1913, 1.283, (1.8061, 33.3)),  # 10
        (6.946, 2.5666, (1.497, 81.6)),
        (-30.5482, 1.5, None),
        (47.9863, 1.2445, (1.53172, 48.8)),
        (-148.9492, d14, None),
        (-92.8234, 0.3, (1.81, 41)),  # 15
        (14.2131, d16, None),
        (32.7215, 3.3838, (1.81, 41)),
        (-83.6825, d18, None),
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
