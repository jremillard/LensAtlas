"""US10133041B2/example-2: zoom lens, 13 elements, 4.87 to 129.66 mm, f/1.24 to 4.56. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d24
    1: (4.87, 1.24, 34.545, 0.7, 22.32, 10.25, 6.46),
    2: (23.98, 2.8, None, 15.44, 7.58, 2.9, 13.8),
    3: (129.66, 4.56, None, 21.97, 1.05, 14.79, 1.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 7.0431e-04, -3.10092e-05, 5.91121e-07, -4.04644e-09, 3.05772e-12, -1.72358e-13),
    9: (0.117, 7.15193e-04, -2.50281e-06, -7.87952e-07, -3.07315e-08, 9.07384e-10, 5.38614e-11),
    16: (-1.302, 7.16092e-06, 9.06954e-08, 4.09711e-10, -9.74176e-12, 6.87749e-14, 0.0),
    17: (-1.583, 6.06033e-05, -1.13303e-07, 4.56807e-10, -2.77046e-12, 2.55367e-14, 0.0),
    23: (0.416, -1.35326e-04, -1.30733e-06, 1.91945e-08, -8.36914e-10, 6.31021e-12, 0.0),
    24: (0.509, 6.89041e-05, 1.52253e-07, -1.42276e-08, -1.8173e-10, 4.72764e-12, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.478, 1.4, (1.85478, 24.8)),  # 1
        (36.372, 7.24, (1.55032, 75.5)),
        (-672.762, 0.15, None),
        (38.653, 3.99, (1.497, 81.61)),
        (135.531, 0.15, None),  # 5
        (23.714, 4.06, (1.59282, 68.63)),
        (64.535, d7, None),
        (-269.601, 0.8, (1.85135, 40.1)),
        (5.963, 2.92, None),
        (-11.581, 0.5, (1.883, 40.76)),  # 10
        (31.642, 0.1, None),
        (15.697, 2.0, (1.95906, 17.47)),
        (-29.294, 0.6, (1.883, 40.76)),
        (0.0, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (14.929, 5.67, (1.8061, 40.88)),
        (-44.292, 0.47, None),
        (33.819, 0.8, (2.001, 29.13)),
        (10.681, 7.39, (1.497, 81.61)),
        (-19.333, 0.5, None),  # 20
        (0.0, 0.6, (2.001, 29.13)),
        (19.611, d22, None),
        (11.171, 5.9, (1.497, 81.61)),
        (-19.776, d24, None),
        (0.0, 2.1, (1.51633, 64.14)),  # 25
        (0.0, 2.0, None),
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
