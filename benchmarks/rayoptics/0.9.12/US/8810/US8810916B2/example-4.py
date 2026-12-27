"""US8810916B2/example-4: zoom lens, 10 elements, 7.55 to 36.86 mm, f/4.14 to 6.24. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (7.55, 4.14, 39.405, 0.32, 5.67, 10.4, 0.63, 3.6),
    2: (17.41, 5.02, None, 5.58, 1.85, 5.55, 5.95, 1.69),
    3: (36.86, 6.24, None, 10.34, 0.53, 0.32, 7.75, 1.69),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.82437e-05, -3.38346e-08),
    10: (-0.984, -1.2993e-04, -7.2321e-06),
    12: (0.0, -2.15959e-04, 1.97863e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.481, 0.69, (1.94595, 17.98)),  # 1
        (13.976, 1.87, (1.7432, 49.34)),
        (-141.589, d3, None),
        (-245.957, 0.63, (2.00272, 19.32)),
        (6.867, 1.63, None),  # 5
        (-14.601, 0.63, (1.79952, 42.22)),
        (5.055, 1.68, (1.94595, 17.98)),
        (43.922, d8, None),
        (0.0, 0.63, None),  # 9: stop
        (20.812, 0.97, (1.62263, 58.16)),  # 10
        (-24.737, d11, None),
        (14.613, 2.93, (1.497, 81.54)),
        (-6.336, 1.38, (1.883, 40.76)),
        (-9.064, d14, None),
        (-1468.568, 0.63, (1.84666, 23.78)),  # 15
        (11.751, d16, None),
        (31.674, 1.92, (1.883, 40.76)),
        (-24.716, 15.62, None),
        (0.0, 1.13, (1.51633, 64.14)),
        (0.0, 1.18, None),  # 20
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
