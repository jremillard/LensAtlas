"""US9372327B2/example-3: zoom lens, 11 elements, 5.13 to 97.01 mm, f/3.7 to 6.92. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22
    1: (5.13, 3.7, 33.59, 0.7, 22.68, 5.5, 5.57),
    2: (34.25, 5.62, 6.46, 20.27, 3.21, 1.57, 18.45),
    3: (97.01, 6.92, 2.29, 29.56, 1.33, 25.34, 4.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.104388, -4.206e-04, -2.31712e-05, 5.05033e-07, -5.60137e-08),
    14: (-6.23141, 1.02032e-04, -2.12332e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.142, 1.0, (1.85478, 24.8)),  # 1
        (30.028, 2.9, (1.497, 81.5)),
        (579.637, 0.2, None),
        (29.581, 2.2, (1.6968, 55.5)),
        (116.032, d5, None),  # 5
        (152.158, 0.65, (1.804, 46.6)),
        (6.515, 3.88, None),
        (-16.396, 0.5, (1.6968, 55.5)),
        (58.903, 0.2, None),
        (15.09, 1.25, (1.95906, 17.5)),  # 10
        (45.612, d11, None),
        (0.0, 0.46, None),  # 12: stop
        (6.052, 2.2, (1.55332, 71.7)),
        (-18.24, 1.16, None),
        (14.479, 0.7, (1.8061, 33.3)),  # 15
        (4.649, 0.42, None),
        (5.639, 1.4, (1.497, 81.5)),
        (9.004, 0.9, None),
        (0.0, d19, None),
        (18.2, 1.8, (1.883, 40.8)),  # 20
        (-32.07, 0.5, (1.80518, 25.4)),
        (62.872, d22, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
