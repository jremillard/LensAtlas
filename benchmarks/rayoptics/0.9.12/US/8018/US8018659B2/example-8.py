"""US8018659B2/example-8: zoom lens, 12 elements, 6.058 to 29.96 mm, f/3.6 to 5.9. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.05811, 3.6049, 36.7, 0.7033, 8.73335, 6.49635, 3.9481, 4.91546),
    2: (13.53447, 3.9258, 15.5, 5.73038, 3.70646, 5.53905, 4.12049, 5.69788),
    3: (29.96037, 5.9, 7.1, 8.03038, 1.40616, 1.20249, 12.65643, 1.5009),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3197, 1.0806e-05, 7.9986e-08, -9.7084e-10),
    11: (-0.2811, 1.6037e-04, -1.8892e-05, 8.0861e-07),
    12: (-1.0, -1e-04, 0.0, 0.0),
    15: (-0.5926, -2.0163e-04, 1.1143e-05, -2.2744e-07),
    16: (-0.761, 3.2549e-04, 8.9816e-06, -2.7426e-07),
    20: (-0.7014, -5.2357e-05, 8.5324e-06, -2.7757e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.8684, 1.0, (2.14352, 17.77)),  # 1
        (13.6116, 1.7, None),
        (0.0, 9.8, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (38.9623, 2.2, (1.7432, 49.34)),  # 5
        (-24.3905, 0.15, None),
        (17.3836, 1.8, (1.8061, 40.92)),
        (-314.9651, d8, None),
        (-24.6323, 0.5, (1.816, 46.62)),
        (12.4982, 0.9, None),  # 10
        (-16.0731, 0.5, (1.73, 16.5)),
        (-6.8351, 0.6, (1.6935, 53.21)),
        (113.3352, d13, None),
        (0.0, d14, None),  # 14: stop
        (6.1962, 2.5, (1.83481, 42.71)),  # 15
        (-18.9117, 0.15, None),
        (11.5005, 1.6, (1.6968, 55.53)),
        (-22.0689, 0.5, (2.00069, 25.46)),
        (4.3037, d19, None),
        (9.1414, 1.6, (1.5254, 56.25)),  # 20
        (28.3468, d21, None),
        (-231.7696, 0.6, (2.14352, 17.77)),
        (15.7331, 2.0, (1.51633, 64.14)),
        (-12.2434, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 25
        (0.0, 0.5005, None),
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
