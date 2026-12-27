"""US7830616B2/example-1: zoom lens, 6 elements, 6.87 to 19.44 mm, f/3.4 to 6.3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (6.87, 3.4, 32.2, 8.99, 4.3),
    2: (11.56, 4.5, None, 3.74, 8.16),
    3: (19.44, 6.3, None, 0.63, 14.64),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.51, 4.9469e-04, -2.3989e-06),
    7: (7.49, 5.1933e-04, 1.3172e-05),
    11: (0.0, 1.6081e-03, -2.6354e-05),
    12: (0.0, 2.142e-03, -4.3613e-05),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (318.4573, 0.8, (1.816, 46.6)),  # 1
        (6.508, 1.8, None),
        (7.6276, 1.2, (1.8467, 23.8)),
        (11.5192, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.9722, 1.4, (1.5891, 61.2)),
        (-14.4512, 0.1, None),
        (5.328, 1.5, (1.7292, 54.7)),
        (-9.7893, 0.6, (1.801, 35)),
        (2.8699, d10, None),  # 10
        (196.1714, 1.8, (1.5327, 56.2)),
        (-10.6332, 2.34, None),
        (0.0, 0.3, (1.5444, 70.5)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5163, 64.1)),  # 15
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
