"""US8031410B2/example-2: zoom lens, 6 elements, 5 to 21.74 mm, f/2.91 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.0, 2.91, 39.835, 19.0, 6.66, 2.11),
    2: (11.5, 4.12, None, 5.82, 6.97, 7.46),
    3: (21.74, 6.0, None, 0.97, 7.82, 15.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.51426e-04, 3.64633e-05, -8.44796e-07, 5.69497e-09),
    2: (0.0, -1.10927e-03, 3.9969e-05, 8.63183e-07, -6.28724e-08),
    3: (0.0, -7.22676e-04, 7.30897e-06, -1.56744e-07, -6.40406e-09),
    4: (0.0, -6.53589e-04, 3.99974e-06, -1.88627e-07, -4.8697e-09),
    6: (-0.345, -3.22516e-04, 2.22027e-06, 1.08211e-07, 0.0),
    9: (11.771, 1.00828e-03, 3.77184e-05, -1.37351e-06, 3.89816e-07),
    10: (-0.399, -1.07359e-03, -8.5442e-05, 1.62897e-06, -1.00663e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.86, 1.9, None),
        (13.76, 1.73, (2.1022, 16.8)),
        (33.656, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.825, 2.4, (1.51633, 64.14)),
        (15.418, 0.5, (1.90366, 31.32)),
        (4.413, 2.15, (1.60738, 56.81)),
        (-13.268, d9, None),
        (-3.4, 1.0, (1.497, 81.54)),  # 10
        (-4.386, d11, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),  # 15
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
