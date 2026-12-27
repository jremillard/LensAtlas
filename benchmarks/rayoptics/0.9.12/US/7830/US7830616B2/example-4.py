"""US7830616B2/example-4: zoom lens, 6 elements, 6.57 to 18.57 mm, f/3.3 to 6.1. RayOptics 0.9.12.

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
    1: (6.57, 3.3, 33.4, 10.32, 4.34),
    2: (11.04, 4.3, None, 4.89, 8.55),
    3: (18.57, 6.1, None, 1.66, 15.64),
}

ASPHERES = {  # surface: K, A4, A6
    6: (-1.75, 6.8403e-04, -1.3098e-05),
    7: (6.4, 4.0542e-04, -5.5291e-06),
    11: (0.0, 1.0613e-03, -5.8857e-07),
    12: (0.0, 1.6429e-03, -1.181e-05),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.6197, 0.8, (1.755, 52.3)),  # 1
        (5.8208, 2.0, None),
        (6.2898, 1.2, (1.8467, 23.8)),
        (7.7463, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.6351, 1.4, (1.5891, 61.2)),
        (-17.3886, 0.2, None),
        (4.9282, 1.5, (1.7292, 54.7)),
        (-11.0829, 0.5, (1.801, 35)),
        (3.0545, d10, None),  # 10
        (74.3455, 1.8, (1.5327, 56.2)),
        (-10.6382, 2.8, None),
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
