"""US9602733B2/example-2: zoom lens, 7 elements, 12.62 to 36.34 mm, f/3.69 to 6.62. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (12.62, 3.69, 45.38, 18.62, 1.5, 4.95),
    2: (21.42, 4.77, None, 7.1, 3.81, 9.73),
    3: (36.34, 6.62, None, 0.3, 6.94, 17.83),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.997, 3.21631e-05, 0.0),
    5: (0.0, 4.30614e-08, -5.15774e-08),
    6: (0.0, 8.0172e-05, -1.23753e-07),
    11: (0.0, -2.68957e-05, -5.90843e-06),
    12: (0.0, 4.70207e-05, -7.57755e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-4899.806, 1.0, (1.883, 40.76)),  # 1
        (10.31, 4.63, None),
        (20.824, 2.51, (1.92286, 18.9)),
        (43.256, d4, None),
        (12.18, 2.54, (1.7432, 49.34)),  # 5
        (101.992, 1.5, None),
        (0.0, 1.75, None),  # 7: stop
        (17.847, 0.8, (1.80518, 25.42)),
        (6.608, 2.8, (1.51823, 58.9)),
        (-24.116, d10, None),  # 10
        (67.284, 0.8, (1.497, 81.61)),
        (10.693, d12, None),
        (-33.128, 2.6, (1.72916, 54.68)),
        (-20.0, 12.34, None),
        (0.0, 2.5, (1.51633, 64.14)),  # 15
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
