"""US8514495B2/table-9: zoom lens, 6 elements, 3 to 8.8 mm, f/3.5 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.0, 3.5, 42.2, 7.325, 1.994, 1.219, 0.999942),
    2: (5.1, 4.6, 24.3, 3.684, 5.737, 1.117, 0.999985),
    3: (8.8, 5.9, 14.0, 0.319, 1.139, 9.08, 1.000071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.232e-03, 2.431e-04, -1.565e-05, 4.676e-06),
    4: (0.0, -7.383e-04, -8.727e-05, 1.192e-04, -1.908e-05),
    6: (0.0, -3.563e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.085e-03, 0.0, 0.0, 0.0),
    10: (0.0, -4.295e-03, 6.693e-04, -1.776e-05, 0.0),
    11: (0.0, -4.405e-03, 4.353e-04, 9.364e-06, 0.0),
    12: (0.0, 5.154e-04, -2.002e-04, 1.794e-05, 0.0),
    13: (0.0, 9.468e-03, -2.045e-03, 3.651e-04, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-34.299, 0.5, (1.6968, 55.5)),  # 1
        (3.1, 0.874, None),
        (8.14, 4.299, (1.63548, 23.9)),
        (36.158, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.583, 2.165, (1.55332, 71.7)),
        (-5.406, 0.4, None),
        (9.827, 0.722, (1.60641, 27.2)),
        (3.673, d9, None),
        (0.0, 0.975, (1.54358, 55.7)),  # 10
        (-14.41, d11, None),
        (15.17, 4.423, (1.68893, 31.2)),
        (11.0, d13, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
