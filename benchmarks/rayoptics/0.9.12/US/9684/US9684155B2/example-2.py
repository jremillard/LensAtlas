"""US9684155B2/example-2: zoom lens, 16 elements, 12.36 to 23.28 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d13, d31
    1: (12.36, 4.12, 60.26, 20.62, 9.4, 40.01),
    2: (17.82, 4.12, 50.52, 6.58, 6.6, 51.17),
    3: (23.28, 4.12, 42.9, 0.44, 3.8, 62.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.42646e-06, -8.86916e-09, 1.26766e-11, -9.48216e-15, 3.74162e-18, -2.77582e-22),
    4: (-1.00193, 9.47246e-06, -3.04033e-08, -9.25956e-11, 1.29892e-13, 0.0, 0.0),
    6: (0.0, 2.20599e-05, 2.45095e-08, 5.49604e-10, -3.00594e-12, 8.33695e-15, 0.0),
    31: (0.0, 2.69196e-05, 2.94334e-08, 8.62945e-10, -6.99775e-12, 3.65541e-14, 0.0),
}  # fmt: skip


def rows(d12, d13, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.54, 2.6, (1.7725, 49.6)),  # 1
        (25.367, 8.07, None),
        (28.749, 2.6, (1.58383, 59.4)),
        (16.316, 10.33, None),
        (100.001, 2.1, (1.854, 40.4)),  # 5
        (32.421, 6.16, None),
        (189.979, 1.3, (1.59522, 67.7)),
        (39.134, 5.01, None),
        (-53.88, 1.2, (1.43875, 94.9)),
        (56.561, 0.15, None),  # 10
        (36.018, 7.45, (1.72047, 34.7)),
        (-99.582, d12, None),
        (0.0, d13, None),
        (0.0, 1.74, None),  # 14: stop
        (20.662, 1.0, (2.001, 29.1)),  # 15
        (15.022, 7.9, (1.6134, 44.3)),
        (-32.08, 1.45, None),
        (-26.143, 0.9, (1.91082, 35.3)),
        (26.601, 3.61, (1.85478, 24.8)),
        (-105.795, 3.69, None),  # 20
        (0.0, 0.0, None),
        (29.922, 0.95, (1.883, 40.8)),
        (14.726, 6.0, (1.497, 81.5)),
        (-106.579, 0.14, None),
        (-86.482, 0.95, (1.76421, 50.4)),  # 25
        (81.303, 0.15, None),
        (21.584, 6.24, (1.497, 81.5)),
        (-28.319, 0.2, None),
        (-261.504, 1.05, (1.883, 40.8)),
        (19.182, 5.48, (1.58313, 59.4)),  # 30
        (-103.197, d31, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
