"""US8351128B2/example-3: zoom lens, 6 elements, 6.05 to 19.5 mm, f/2.88 to 5.35. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (6.05, 2.88, 29.42, 13.7, 4.93, 4.3),
    2: (15.12, 4.52, 14.38, 3.04, 12.22, 5.36),
    3: (23.79, 6.17, 9.25, 0.44, 19.51, 6.42),
    4: (10.63, 3.69, 18.22, 6.04, 8.57, 4.83),
    5: (19.5, 5.35, 11.24, 1.44, 15.86, 5.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-39.6866, -8.54999e-04, 1.02162e-05, -6.66055e-08, 2.90934e-10),
    2: (-3.56714, 1.18808e-03, -5.20546e-05, 5.33892e-07, 1.66565e-08),
    6: (-0.955343, 1.1449e-03, 1.05381e-05, 3.96259e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (14.025, 1.0, (1.84954, 40.1)),  # 1
        (4.307, 1.5, None),
        (8.432, 1.65, (1.92286, 18.9)),
        (13.747, d4, None),
        (0.0, -0.3, None),  # 5: stop
        (4.094, 1.7, (1.84954, 40.1)),
        (14.36, 0.5, (1.80809, 22.8)),
        (3.553, 0.8, None),
        (12.687, 1.1, (1.7725, 49.6)),
        (-22.698, 0.1, None),  # 10
        (0.0, d11, None),
        (25.054, 1.3, (1.60311, 60.6)),
        (166.191, d13, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 15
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
