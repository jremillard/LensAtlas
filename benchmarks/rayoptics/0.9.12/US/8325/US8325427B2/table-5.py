"""US8325427B2/table-5: zoom lens, 7 elements, 3.5 to 10.5 mm, f/1.9 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d16
    1: (3.5, 1.9, 57.2, 11.528, 8.398, 3.916221),
    2: (6.1, 2.3, 31.9, 2.894, 5.65, 6.664319),
    3: (10.5, 3.5, 18.5, 1.124, 0.999, 11.31518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.394, -1.28e-04, -6.416e-06, -1.151e-06, 8.412e-08, -4.247e-10),
    9: (1.094, -5.724e-05, -1.788e-05, 7.279e-07, -4.153e-08, 2.25e-09),
    13: (0.164, -4.773e-04, -2.736e-05, -7.76e-07, -2.677e-08, -8.824e-10),
    14: (19.785, 2.837e-04, -2.564e-05, 4.84e-06, -6.551e-07, 2.301e-08),
}  # fmt: skip


def rows(d6, d7, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.785, 0.8, (1.816, 46.6)),  # 1
        (6.888, 4.325, None),
        (-60.025, 0.8, (1.757, 47.7)),
        (11.183, 0.469, None),
        (10.702, 2.376, (1.84666, 23.8)),  # 5
        (49.256, d6, None),
        (0.0, d7, None),  # 7: stop
        (13.527, 1.619, (1.65, 60.7)),
        (-35.528, 0.1, None),
        (6.638, 2.434, (1.51742, 52.2)),  # 10
        (-56.869, 3.533, (1.80518, 25.5)),
        (5.386, 1.424, None),
        (8.198, 2.517, (1.61545, 59.5)),
        (-21.145, 1.26, None),
        (0.0, 1.0, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
