"""US7630141B2/example-2: zoom lens, 11 elements, 6 to 79.99 mm, f/3.34 to 4.95. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22, d24
    1: (6.0, 3.34, 30.9, 0.8, 24.53, 2.16, 2.63, 5.1, 4.987262),
    2: (21.9, 3.84, 9.3, 18.73, 7.94, 2.31, 3.73, 10.13, 4.984775),
    3: (79.99, 4.95, 2.6, 30.24, 1.69, 5.57, 15.27, 1.92, 4.985474),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.49846, 2.27368e-04, -6.59585e-07, -9.99386e-08, 3.92484e-09),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.4429, 1.1, (1.805181, 25.4)),  # 1
        (24.2372, 3.3, (1.48749, 70.2)),
        (110.4237, 0.2, None),
        (32.7375, 2.5, (1.696797, 55.5)),
        (153.202, d5, None),  # 5
        (26.3687, 0.8, (1.804, 46.6)),
        (6.5704, 3.8934, None),
        (-18.9046, 0.7, (1.603112, 60.6)),
        (26.4998, 0.7, None),
        (13.7742, 1.6, (1.92286, 18.9)),  # 10
        (30.6924, d11, None),
        (0.0, 2.2, None),  # 12: stop
        (9.2003, 3.0, (1.583126, 59.4)),
        (-61.1241, 2.4, None),
        (25.9673, 0.7, (1.84666, 23.9)),  # 15
        (8.7391, 0.8, None),
        (25.1623, 2.0, (1.48749, 70.2)),
        (-21.3178, d18, None),
        (38.4933, 1.0, (1.48749, 70.2)),
        (22.0, d20, None),  # 20
        (13.4, 2.0, (1.48749, 70.2)),
        (-175.172, d22, None),
        (0.0, 0.8, (1.49831, 65.1)),
        (0.0, d24, None),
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
