"""US8873155B2/example-2: zoom lens, 11 elements, 6.24 to 29.89 mm, f/1.8 to 2.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d20
    1: (6.24, 1.8, 37.26, 0.69, 17.65, 3.71, 5.38),
    2: (13.38, 2.1, None, 7.8, 5.08, 3.66, 9.46),
    3: (29.89, 2.6, None, 17.49, 0.6, 12.74, 9.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.725807, -1.37243e-04, -8.01701e-07, 2.27348e-08, -1.21095e-10),
    11: (0.0, -2.76945e-05, 2.79454e-06, -1.45975e-08, 0.0),
    13: (0.0, -2.0987e-04, 5.04476e-06, -8.20527e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.118, 1.0, (1.95906, 17.5)),  # 1
        (20.642, 5.31, (1.883, 40.8)),
        (85.837, d3, None),
        (44.702, 0.7, (1.91082, 35.3)),
        (8.129, 5.02, None),  # 5
        (-31.25, 0.5, (1.6516, 58.5)),
        (22.121, 1.41, None),
        (18.405, 1.7, (2.10205, 16.8)),
        (41.248, d9, None),
        (12.509, 2.86, (1.7725, 49.5)),  # 10
        (-31.063, 0.9, None),
        (0.0, 0.9, None),  # 12: stop
        (14.758, 2.29, (1.59522, 67.7)),
        (-25.169, 0.5, (1.85478, 24.8)),
        (9.512, 1.76, None),  # 15
        (-13.012, 1.72, (1.497, 81.5)),
        (-8.103, d17, None),
        (17.073, 2.75, (1.91082, 35.3)),
        (-66.87, 0.5, (1.95906, 17.5)),
        (84.668, d20, None),  # 20
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
