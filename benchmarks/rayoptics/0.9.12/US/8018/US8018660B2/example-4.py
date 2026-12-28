"""US8018660B2/example-4: zoom lens, 10 elements, 3.8 to 52.43 mm, f/1.85 to 2.93. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.8, 1.85, 25.35, 0.65, 20.84, 4.41, 7.27),
    2: (23.36, 2.29, 4.41, 15.56, 5.93, 2.03, 9.66),
    3: (52.43, 2.93, 1.97, 19.29, 2.2, 6.73, 4.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.263365, -1.70414e-05, 1.17295e-05, 2.82997e-07, 7.52104e-10),
    14: (-11.0995, 1.95663e-04, 2.58455e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.563, 1.0, (1.84666, 23.8)),  # 1
        (17.233, 3.65, (1.6968, 55.5)),
        (95.909, 0.2, None),
        (20.115, 2.49, (1.713, 53.9)),
        (44.929, d5, None),  # 5
        (27.958, 0.75, (1.83481, 42.7)),
        (4.668, 2.04, None),
        (-23.844, 0.7, (1.804, 46.6)),
        (12.368, 0.7, None),
        (10.214, 1.3, (1.92286, 18.9)),  # 10
        (50.247, d11, None),
        (0.0, 0.8, None),  # 12: stop
        (7.898, 3.25, (1.58313, 59.4)),
        (-14.208, 0.5, None),
        (101.527, 0.7, (2.00069, 25.5)),  # 15
        (12.973, d16, None),
        (20.095, 0.4, (2.00069, 25.5)),
        (12.8, 1.3, (1.722, 67)),
        (-17.649, d19, None),
        (0.0, 1.5, (1.51633, 64.1)),  # 20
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
