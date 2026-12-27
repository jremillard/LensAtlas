"""US9134517B2/example-9: zoom lens, 12 elements, 14.28 to 97.91 mm, f/4.1 to 6.49. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d22
    1: (14.28, 4.1, 41.755, 0.5, 12.8, 2.79, 3.69),
    2: (37.4, 5.78, None, 12.71, 5.96, 5.33, 14.0),
    3: (97.91, 6.49, None, 26.29, 0.5, 7.97, 16.22),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-1.36, 3.34664e-05, 6.49603e-07),
    16: (0.0, 1.4858e-04, 0.0),
    21: (0.0, -2.75069e-04, 0.0),
    22: (0.0, -2.85405e-04, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0, 1.1, (2.00069, 25.46)),  # 1
        (32.697, 0.2, None),
        (32.754, 3.97, (1.741, 52.64)),
        (144.902, 0.15, None),
        (38.443, 3.27, (1.72916, 54.68)),  # 5
        (176.544, d6, None),
        (82.861, 0.7, (1.83481, 42.71)),
        (10.825, 3.66, None),
        (-30.677, 0.7, (1.7725, 49.6)),
        (60.221, 0.83, None),  # 10
        (24.497, 1.62, (1.94595, 17.98)),
        (-213.236, 1.39, None),
        (-16.012, 0.7, (1.816, 46.62)),
        (-67.513, d14, None),
        (11.004, 2.93, (1.59201, 67.02)),  # 15
        (-23.395, 1.8, None),
        (0.0, 1.2, None),  # 17: stop
        (31.846, 0.65, (1.90366, 31.32)),
        (7.861, 3.09, (1.51823, 58.9)),
        (-15.403, d20, None),  # 20
        (-79.786, 0.9, (1.52542, 55.78)),
        (11.017, d22, None),
        (-45.414, 3.88, (1.51742, 52.43)),
        (-15.876, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),  # 25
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
