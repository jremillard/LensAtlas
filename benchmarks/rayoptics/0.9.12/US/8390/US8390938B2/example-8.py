"""US8390938B2/example-8: zoom lens, 7 elements, 3.74 to 21.56 mm, f/2.88 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (3.74, 2.88, 51.31, 21.24, 2.49, 3.66),
    2: (9.8, 4.54, None, 6.4, 10.25, 3.39),
    3: (21.56, 6.0, None, 1.5, 24.29, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.99446e-05, -9.63628e-07, 2.04237e-10, 0.0),
    2: (-3.135, 7.80651e-04, -6.85124e-06, 2.07357e-08, -3.80663e-10),
    6: (0.136, -7.37642e-04, 6.42851e-05, -1.15529e-05, 7.546e-07),
    7: (0.0, 6.91906e-05, 6.98701e-05, -1.11219e-05, 8.38141e-07),
    14: (0.0, 1.10831e-03, -8.00999e-06, 1.76e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-74.353, 0.7, (1.883, 40.76)),  # 1
        (6.93, 2.5, None),
        (14.744, 1.9, (2.1022, 16.8)),
        (31.398, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.727, 1.8, (1.61881, 63.85)),
        (-22.82, 0.3, None),
        (8.051, 1.75, (1.57099, 50.8)),
        (-17.795, 0.6, (1.90366, 31.32)),
        (4.701, 0.8, None),  # 10
        (15.493, 1.1, (1.531, 55.6)),
        (-38.885, d12, None),
        (-12.297, 1.3, (1.883, 40.76)),
        (-6.969, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
