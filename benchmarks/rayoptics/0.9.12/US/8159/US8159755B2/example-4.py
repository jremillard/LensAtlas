"""US8159755B2/example-4: zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d15
    1: (4.8, 3.4, 43.695, 14.78, 2.05, 2.78),
    2: (10.6, 5.4, None, 4.68, 7.61, 2.95),
    3: (23.06, 6.0, None, 0.15, 19.97, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-8.286, 2.70135e-04, -3.06139e-06, 6.07043e-09),
    2: (-0.52, 1.3196e-04, 8.17043e-06, -2.42436e-07),
    6: (0.0, -7.90621e-04, 1.36276e-05, -7.01844e-08),
    7: (0.0, 9.5354e-04, 4.69789e-05, -3.19366e-06),
    10: (0.0, 2.94676e-03, 2.84517e-04, 2.20035e-05),
    11: (0.0, 2.90009e-04, -5.95917e-05, 4.57609e-05),
    16: (0.0, -1.17898e-03, 2.18877e-05, 0.0),
    17: (0.0, -7.51401e-05, 3.8501e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-30.761, 0.85, (1.85135, 40.1)),  # 1
        (6.598, 1.3, None),
        (10.221, 1.8, (2.0018, 19.3)),
        (24.961, d4, None),
        (0.0, 0.0, None),  # 5
        (4.803, 1.8, (1.85135, 40.1)),
        (-24.28, 0.1, None),
        (49.783, 1.4, (2.00069, 25.46)),
        (3.452, 0.4, None),
        (6.315, 1.3, (1.5254, 56)),  # 10
        (-14.385, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-100.0, 0.6, (1.883, 40.76)),
        (11.0, 2.3, (1.83481, 42.71)),
        (-13.46, d15, None),  # 15
        (-9.8, 0.7, (1.5254, 56)),
        (-22.932, 0.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.37, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
