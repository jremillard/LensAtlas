"""US9939620B2/data-3: zoom lens, 13 elements, 4 to 155.31 mm, f/1.65 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.0, 1.65, 36.85, 0.58, 37.05, 4.64, 8.75),
    2: (9.71, 1.92, 17.17, 11.37, 19.6, 6.85, 13.2),
    3: (42.23, 2.74, 4.06, 23.87, 6.09, 3.19, 17.87),
    4: (155.31, 4.9, 1.11, 28.98, 1.8, 18.19, 2.05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, -2.16198e-05, -1.62899e-08, -1.14778e-09),
    17: (-1.91247, 4.91855e-05, -2.11045e-07, 0.0),
    22: (-1.52968, 1.83889e-05, -1.3795e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.694, 1.25, (1.85478, 24.8)),  # 1
        (36.692, 5.09, (1.497, 81.5)),
        (351.098, 0.15, None),
        (37.818, 3.63, (1.59522, 67.7)),
        (144.011, 0.1, None),  # 5
        (32.749, 2.61, (1.59522, 67.7)),
        (70.333, d7, None),
        (113.068, 0.45, (2.001, 29.1)),
        (7.545, 3.71, None),
        (-33.501, 0.4, (1.91082, 35.3)),  # 10
        (23.071, 0.12, None),
        (14.104, 3.4, (1.95906, 17.5)),
        (-19.233, 0.4, (2.001, 29.1)),
        (59.892, d14, None),
        (0.0, 0.34, None),  # 15: stop
        (12.356, 3.24, (1.58313, 59.4)),
        (-43.588, 6.06, None),
        (-33.488, 0.45, (2.001, 29.1)),
        (16.641, 1.98, None),
        (41.86, 2.22, (1.48749, 70.2)),  # 20
        (-14.224, d21, None),
        (15.458, 2.66, (1.55332, 71.7)),
        (-20.46, 0.5, (1.85478, 24.8)),
        (-28.023, d24, None),
        (0.0, 1.44, (1.51633, 64.1)),  # 25
        (0.0, 3.81, None),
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
