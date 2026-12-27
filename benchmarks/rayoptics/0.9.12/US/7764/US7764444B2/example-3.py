"""US7764444B2/example-3: zoom lens, 5 elements, 5.77 to 22.2 mm, f/2.91 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 2.91, 38.25, 18.52, 1.8, 6.32),
    2: (11.0, 3.81, None, 7.05, 1.77, 10.62),
    3: (22.2, 6.0, None, 1.5, 19.36, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.948, -1.22782e-04, 2.59208e-06, -2.23252e-07, 3.49305e-09),
    6: (-0.37, 9.73136e-05, 1.94831e-05, -1.31372e-06, 6.11195e-08),
    9: (0.0, 1.76178e-03, 1.06045e-04, -1.67422e-06, 1.30027e-06),
    12: (0.0, 2.35677e-04, -6.93308e-05, 5.91438e-06, -1.72314e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-25.824, 0.7, (1.83441, 37.28)),  # 1
        (5.491, 1.41, None),
        (11.526, 2.0, (2.00069, 25.46)),
        (1050.736, d4, None),
        (0.0, -0.51, None),  # 5: stop
        (4.676, 4.65, (1.53113, 55.3)),
        (-11.538, 0.1, None),
        (-29.249, 0.7, (1.92286, 20.88)),
        (17.47, 0.46, None),
        (0.0, d10, None),  # 10
        (-69.689, 1.51, (1.53113, 55.3)),
        (-34.749, d12, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.45, None),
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
