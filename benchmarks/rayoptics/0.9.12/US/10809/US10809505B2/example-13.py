"""US10809505B2/example-13: zoom lens, 9 elements, 3.43 to 15.43 mm, f/2.25 to 4.25. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (3.43, 2.25, 75.445, 26.52, 2.4, 3.8),
    2: (7.35, 3.14, None, 11.48, 3.74, 8.4),
    3: (15.43, 4.25, None, 1.5, 11.69, 7.15),
}

ASPHERES = {  # surface: K, A4, A6
    8: (0.0, -6.97907e-05, 5.82419e-07),
    9: (0.0, 2.51575e-04, 8.13644e-07),
    15: (0.0, -5.10191e-04, 1.93625e-05),
    16: (0.0, -2.47563e-04, 2.06916e-05),
    17: (0.0, 1.4497e-04, 2.8655e-05),
    18: (0.0, 8.43482e-04, 2.88486e-05),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.695, 1.2, (1.883, 40.76)),  # 1
        (10.937, 6.07, None),
        (-25.633, 1.0, (1.72916, 54.68)),
        (13.233, 2.0, None),
        (21.989, 3.0, (1.92286, 18.9)),  # 5
        (111.962, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.61, 2.06, (1.7432, 49.34)),
        (-718.906, 0.5, None),
        (50.0, 1.23, (1.762, 40.1)),  # 10
        (-40.515, 0.5, None),
        (95.054, 0.8, (1.90366, 31.32)),
        (5.527, 3.71, (1.497, 81.61)),
        (-12.217, d14, None),
        (-53.02, 0.8, (1.53071, 55.69)),  # 15
        (10.247, d16, None),
        (-51.479, 1.91, (1.53071, 55.69)),
        (-8.306, 1.5, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
