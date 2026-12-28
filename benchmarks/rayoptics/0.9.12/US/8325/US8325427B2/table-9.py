"""US8325427B2/table-9: zoom lens, 7 elements, 3.5 to 11.2 mm, f/1.9 to 3.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 62.8, 10.571, 8.843, 3.221326),
    2: (6.3, 2.3, 31.4, 2.173, 5.991, 6.073797),
    3: (11.2, 3.8, 17.4, 1.012, 0.999, 11.066248),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.301, -3.989e-05, 4.775e-07, 4.889e-09, -1.621e-10, -1.106e-11),
    8: (-0.649, 1.04e-04, 2.872e-05, -1.275e-06, 5.313e-08, 3.757e-09),
    9: (2.519, 2.075e-04, 1.712e-05, 9.875e-07, -1.187e-07, 1.011e-08),
    13: (0.231, -3.215e-04, -4.854e-05, 2.656e-06, -2.312e-09, -7.586e-09),
    14: (33.634, 3.157e-04, -2.655e-05, 5.209e-06, -6.593e-07, 2.596e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.365, 1.0, (1.834, 42.6)),  # 1
        (7.4, 4.365, None),
        (-28.901, 0.9, (1.7725, 49.6)),
        (11.43, 0.211, None),
        (10.552, 2.545, (1.80518, 25.5)),  # 5
        (157.222, d6, None),
        (0.0, d7, None),  # 7: stop
        (11.659, 1.737, (1.65, 60.7)),
        (-45.0, 0.1, None),
        (5.83, 2.796, (1.54072, 47.2)),  # 10
        (-67.695, 2.356, (1.84666, 23.8)),
        (4.774, 1.393, None),
        (7.3, 3.0, (1.61845, 49.5)),
        (-34.774, 1.26, None),
        (0.0, 1.0, (1.5168, 64.2)),  # 15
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
