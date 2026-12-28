"""US7616386B2/example-7: zoom lens, 13 elements, 3.912 to 79.999 mm, f/1.83 to 3.69. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d21
    1: (3.9122, 1.83, 32.06, 0.5, 27.76047, 2.36314, 10.92557),
    2: (17.85, 2.33, 7.82, 17.21963, 11.04084, 7.42124, 5.86747),
    3: (79.9994, 3.69, 1.75, 27.03909, 1.22138, 2.14799, 11.14072),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-1.26921, 1.85516e-04, -7.25684e-07, -7.9018e-08, 1.0194e-09),
}  # fmt: skip


def rows(d6, d12, d18, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.3863, 1.2, (1.84666, 29.4)),  # 1
        (28.39763, 0.12827, None),
        (29.34852, 3.5, (1.83, 59)),
        (734.29207, 0.15, None),
        (25.76807, 2.2, (1.48749, 70.2)),  # 5
        (65.14833, d6, None),
        (30.53921, 0.6, (1.882997, 40.8)),
        (6.67815, 2.15, None),
        (-9.34365, 0.6, (1.804, 46.6)),
        (16.16627, 0.85, None),  # 10
        (18.1712, 1.8, (1.808095, 22.8)),
        (-33.66452, d12, None),
        (0.0, 1.3, None),  # 13: stop
        (59.09637, 2.4, (1.719995, 50.2)),
        (-20.71318, 0.2, None),  # 15
        (25.37819, 4.4, (1.696797, 55.5)),
        (-9.45301, 0.7, (1.84666, 23.9)),
        (-33.54028, d18, None),
        (-12.36401, 1.8, (1.84666, 23.9)),
        (-7.3688, 0.6, (1.603112, 60.6)),  # 20
        (19.13063, d21, None),
        (15.19297, 0.6, (1.84666, 23.9)),
        (7.54403, 6.8, (1.583126, 59.4)),
        (-9.23242, 5.0, None),
        (0.0, 2.0, (1.51633, 64.1)),  # 25
        (0.0, 2.60076, None),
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
