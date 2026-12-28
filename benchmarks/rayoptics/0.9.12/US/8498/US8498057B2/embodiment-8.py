"""US8498057B2/embodiment-8: zoom lens, 6 elements, 4.7 to 22.2 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.5, 42.5, 16.691, 2.858, 3.789, 0.590606),
    2: (10.0, 5.3, 22.5, 6.169, 10.255, 2.776, 0.590532),
    3: (22.2, 6.0, 10.4, 0.55, 23.671, 1.8, 0.590291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.469e-05, 8.968e-07, 2.215e-07, -5.423e-09),
    4: (0.0, -3.177e-04, -4.275e-06, 3.587e-07, -1.09e-08),
    9: (3.247, -1.384e-03, -1.091e-04, 3.803e-07, -5.841e-07),
    10: (-0.04, 1.035e-03, 1.902e-05, -6.432e-06, 2.487e-07),
    11: (0.0, 5.933e-04, -3.927e-05, 3.051e-06, -7.615e-08),
    12: (0.0, 1.087e-03, -6.513e-05, 4.372e-06, -1.043e-07),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-117.193, 0.7, (1.755, 52.3)),  # 1
        (6.806, 1.92, None),
        (15.85, 1.93, (1.6355, 23.9)),
        (134.772, d4, None),
        (0.0, 0.65, None),  # 5: stop
        (6.547, 2.28, (1.883, 40.8)),
        (-23.983, 0.74, (1.94594, 18)),
        (43.225, 0.696, None),
        (7.698, 1.0, (1.6355, 23.9)),
        (4.633, d10, None),  # 10
        (47.365, 1.83, (1.54358, 55.7)),
        (-12.336, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
