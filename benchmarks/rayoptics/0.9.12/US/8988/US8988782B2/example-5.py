"""US8988782B2/example-5: zoom lens, 8 elements, 3.69 to 22.6 mm, f/2.88 to 6.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.8, 16.49, 0.85, 1.81, 4.31),
    2: (12.68, 4.48, 16.99, 2.3, 9.43, 3.42, 4.5),
    3: (22.6, 6.08, 9.73, 0.54, 11.78, 12.87, 3.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20849.6, -1.48263e-04, 3.38776e-06, -5.78204e-08, 3.03175e-10),
    2: (-1.72158, 9.21392e-04, -1.50267e-05, 3.16069e-07, -7.24765e-09),
    6: (-0.26333, -2.3139e-04, -1.43472e-05, 1.90977e-06, -2.43012e-07),
    7: (26221.5, 4.46263e-04, -6.27347e-06, 1.1837e-06, -2.6506e-07),
    12: (0.10366, -1.00949e-04, -2.14546e-05, 4.67602e-07, -1.22743e-07),
    17: (12.8187, 3.17859e-04, -1.23295e-05, 6.23264e-07, -1.10328e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1009.011, 0.7, (1.85135, 40.1)),  # 1
        (4.613, 2.28, None),
        (10.086, 1.4, (2.14352, 17.8)),
        (18.318, d4, None),
        (0.0, -0.3, None),  # 5
        (6.727, 1.82, (1.83441, 37.3)),
        (-598.304, 0.2, None),
        (7.165, 0.89, (1.497, 81.5)),
        (24.074, 0.4, (1.92286, 20.9)),
        (4.957, 1.13, None),  # 10
        (-26.844, 0.96, (1.55332, 71.7)),
        (-5.99, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (33.937, 0.7, (1.48749, 70.2)),
        (11.087, d15, None),  # 15
        (19.516, 1.58, (1.58313, 59.4)),
        (-28.181, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.15, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
