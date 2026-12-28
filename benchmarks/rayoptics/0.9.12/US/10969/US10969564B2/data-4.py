"""US10969564B2/data-4: zoom lens, 12 elements, 9.06 to 42.7 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d16, d18, d20, d24
    1: (9.06, 1.85, 35.52, 0.38, 13.14, 6.73, 7.85, 3.59, 2.57, 4.09),
    2: (20.0, 2.54, 20.74, 7.02, 1.73, 4.83, 5.77, 7.63, 3.69, 8.43),
    3: (42.7, 2.88, 10.47, 18.7, 0.97, 0.15, 1.0, 14.14, 9.22, 3.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.91937e-06, -1.3682e-07, 7.77174e-10, -4.3882e-12),
    11: (0.0, -2.50305e-05, -2.36043e-08, 0.0, 0.0),
    12: (0.0, 1.65996e-05, 1.94702e-08, -2.62546e-10, 0.0),
    19: (0.0, -1.93284e-05, -1.62168e-07, -5.78277e-11, 7.96367e-13),
    23: (0.0, -3.65896e-05, -2.29863e-08, 3.86575e-09, -3.92077e-11),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.98, 0.85, (1.94595, 18)),  # 1
        (23.269, 3.95, (1.76385, 48.5)),
        (212.933, d3, None),
        (116.967, 0.56, (1.7725, 49.6)),
        (11.1, 4.47, None),  # 5
        (-22.449, 0.4, (1.55332, 71.7)),
        (21.206, 0.06, None),
        (19.038, 1.24, (1.94595, 18)),
        (40.549, d9, None),
        (0.0, d10, None),  # 10: stop
        (15.86, 2.44, (1.8208, 42.7)),
        (-86.678, 0.1, None),
        (12.48, 2.39, (1.59522, 67.7)),
        (99.885, 0.45, (1.85478, 24.8)),
        (10.318, 2.33, None),  # 15
        (0.0, d16, None),
        (20.775, 2.19, (1.713, 53.9)),
        (-439.854, d18, None),
        (50.598, 1.83, (1.4971, 81.6)),
        (-42.568, d20, None),  # 20
        (-18.473, 0.55, (1.8081, 22.8)),
        (-244.725, 0.1, None),
        (22.243, 1.78, (1.85135, 40.1)),
        (85.135, d24, None),
        (0.0, 1.2, (1.51633, 64.1)),  # 25
        (0.0, 1.0, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
