"""US12372764B2/example-4: zoom lens, 12 elements, 100.01 to 350.01 mm, f/5.8 to 8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d17, d20, d22
    1: (100.01, 5.8, 12.21, 20.44, 36.85, 17.18, 11.26, 10.0, 48.68),
    2: (181.05, 7.02, 6.81, 54.13, 20.92, 11.36, 8.69, 38.5, 44.5),
    3: (350.01, 8.0, 3.54, 91.63, 3.19, 4.88, 1.0, 75.05, 39.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -5.75946e-05, 5.33432e-08, 7.02179e-10, -4.69444e-12, 1.5306e-14),
    17: (0.0, -4.17692e-05, 6.39652e-08, 6.52144e-10, -5.41304e-12, 1.71572e-14),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.194, 3.32, (1.48749, 70.2)),  # 1
        (556.213, 0.15, None),
        (169.321, 1.9, (1.6134, 44.3)),
        (59.78, 7.39, (1.497, 81.5)),
        (-492.395, d5, None),  # 5
        (-250.411, 1.0, (1.755, 52.3)),
        (25.858, 2.85, (2.0509, 26.9)),
        (43.298, d8, None),
        (0.0, 0.6, None),  # 9: stop
        (31.879, 4.94, (1.497, 81.5)),  # 10
        (131.83, 9.29, None),
        (-30.439, 1.3, (2.00069, 25.5)),
        (-43.792, d13, None),
        (35.88, 4.3, (1.497, 81.5)),
        (-37.877, 8.0, None),  # 15
        (-26.275, 2.5, (1.6804, 18.1)),
        (-29.773, d17, None),
        (-176.955, 2.56, (2.00069, 25.5)),
        (-29.993, 0.95, (1.83481, 42.7)),
        (32.008, d20, None),  # 20
        (44.117, 4.0, (1.48749, 70.2)),
        (78.183, d22, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
