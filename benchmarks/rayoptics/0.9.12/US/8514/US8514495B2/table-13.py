"""US8514495B2/table-13: zoom lens, 6 elements, 4 to 11.4 mm, f/3.5 to 5.9. RayOptics 0.9.12.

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
    1: (4.0, 3.5, 34.7, 8.378, 2.187, 3.174, 1.000097),
    2: (5.05, 4.0, 25.9, 6.364, 4.346, 3.029, 1.000317),
    3: (11.4, 5.9, 10.8, 0.292, 1.187, 12.26, 1.00014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.415e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.446e-03, 0.0, 0.0, 0.0),
    10: (0.0, 5.525e-04, -1.559e-04, 9.051e-06, 0.0),
    11: (0.0, 2.841e-04, -4.881e-05, 2.409e-06, 0.0),
    12: (0.0, 1.304e-04, 4.471e-04, -7.823e-05, 4.892e-06),
    13: (0.0, -5.8e-03, 5.656e-03, -1.023e-03, 1.286e-04),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-21.004, 0.5, (1.6968, 55.5)),  # 1
        (4.728, 1.673, None),
        (5.979, 5.069, (1.63548, 23.9)),
        (10.551, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.815, 1.168, (1.59201, 67)),
        (-7.943, 0.4, None),
        (28.696, 0.705, (1.60641, 27.2)),
        (4.875, d9, None),
        (0.0, 0.952, (1.54358, 55.7)),  # 10
        (-15.092, d11, None),
        (10.239, 4.423, (1.60641, 27.2)),
        (8.5, d13, None),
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
