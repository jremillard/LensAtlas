"""US7085071B2/data-7: zoom lens, 9 elements, 5.003 to 14.599 mm, f/2.79 to 3.67. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11, d14, d17
    1: (5.00327, 2.7874, 32.7, 0.89789, 7.02554, 7.60185, 1.1991, 4.85516),
    2: (8.70141, 2.9911, None, 4.73864, 3.18395, 5.48916, 3.70255, 4.4672),
    3: (14.59861, 3.672, None, 6.92497, 0.99855, 0.99961, 11.15676, 1.4997),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.2457e-04, -2.3766e-06, 9.653e-09),
    3: (0.0, -3.1994e-04, -1.3962e-06, -2.3846e-08),
    5: (0.0, 1.7113e-03, -5.7828e-05, 1.0238e-06),
    6: (0.0, 6.9964e-04, 2.266e-06, -6.1362e-06),
    14: (0.0, -1.4803e-04, 4.4265e-06, 2.5493e-08),
    15: (0.0, -4.1739e-04, 4.7964e-06, -1.0438e-07),
}  # fmt: skip


def rows(d4, d8, d11, d14, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.5531, 11.4994, (1.74, 28.3)),  # 1
        (0.0, 0.15, None),
        (8.2326, 3.0, (1.6935, 53.21)),
        (1360.9007, d4, None),
        (-17.3683, 0.9, (1.58313, 59.38)),  # 5
        (4.0794, 1.2997, None),
        (7.9053, 1.1, (1.84666, 23.78)),
        (12.2166, d8, None),
        (0.0, 0.9, None),  # 9: stop
        (12.2928, 1.0, (1.48749, 70.23)),  # 10
        (164.2683, d11, None),
        (44.1794, 0.7, (1.84666, 23.78)),
        (10.0024, 2.2995, (1.6935, 53.21)),
        (-13.4933, d14, None),
        (6.8596, 2.3, (1.58313, 59.38)),  # 15
        (40.0, 0.7, (1.84666, 23.78)),
        (13.8516, d17, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 20
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
