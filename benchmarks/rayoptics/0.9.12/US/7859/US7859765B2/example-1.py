"""US7859765B2/example-1: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.31 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d14
    1: (6.46, 3.31, 33.44, 0.6, 12.57, 5.22, 4.79),
    2: (10.9, 4.32, None, 3.37, 5.68, 4.84, 9.29),
    3: (18.61, 6.0, None, 0.6, 1.5, 4.72, 16.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.995, 8.86364e-05, -1.36794e-06, 9.48088e-08, -1.27868e-09),
    3: (0.0, -8.08906e-04, 4.52266e-07, -1.05791e-06, 0.0),
    4: (13073.884, -1.96823e-04, -1.48392e-05, -5.72156e-07, 4.81467e-09),
    7: (0.0, -1.20746e-04, 5.92893e-06, -2.74132e-07, 1.07999e-08),
    9: (0.0, -2.41925e-04, 4.71805e-06, 3.967e-08, 0.0),
    12: (0.0, 1.81119e-03, 8.4161e-05, 3.96164e-07, 7.96156e-07),
    13: (-11.682, -1.68789e-03, 5.61511e-05, -4.53373e-07, -1.35706e-07),
}  # fmt: skip


def rows(d4, d7, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-9.669, 7.2, (1.883, 40.76)),  # 1
        (0.0, 0.2, None),
        (12.688, 1.5, (1.8061, 40.92)),
        (-462.757, d4, None),
        (-10.258, 0.8, (1.883, 40.76)),  # 5
        (14.005, 1.54, (1.82114, 24.06)),
        (-34.185, d7, None),
        (0.0, -0.5, None),  # 8: stop
        (4.98, 2.3, (1.58313, 59.38)),
        (22.87, 0.58, (1.84666, 23.78)),  # 10
        (7.514, 2.5, (1.59201, 67.02)),
        (-75.687, d12, None),
        (-9.866, 1.0, (1.52542, 55.78)),
        (-18.904, d14, None),
        (0.0, 0.5, (1.53996, 59.45)),  # 15
        (0.0, 0.27, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.23, None),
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
