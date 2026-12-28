"""US9958654B2/data-9: zoom lens, 10 elements, 3.09 to 31.19 mm, f/1.85 to 2.47. RayOptics 0.9.12.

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
    1: (3.09, 1.85, 27.02, 0.46, 10.33, 3.11, 2.82),
    2: (10.29, 2.02, 8.7, 6.65, 4.14, 1.79, 4.14),
    3: (31.19, 2.47, 2.89, 10.13, 0.67, 5.34, 0.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.44701e-03, 5.78416e-05, -5.51546e-06, 8.28081e-07),
    14: (0.0, 2.73274e-03, 1.12301e-04, 0.0, 0.0),
    17: (0.0, 5.07189e-04, -4.63233e-04, 1.41768e-04, -1.65697e-05),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.241, 0.6, (1.92286, 18.9)),  # 1
        (11.862, 2.5, (1.59522, 67.7)),
        (86.443, 0.15, None),
        (12.421, 1.86, (1.91082, 35.3)),
        (36.855, d5, None),  # 5
        (33.489, 0.35, (1.83481, 42.7)),
        (3.493, 1.91, None),
        (-11.59, 0.3, (1.59522, 67.7)),
        (7.91, 0.1, None),
        (6.328, 1.02, (1.92286, 18.9)),  # 10
        (18.159, d11, None),
        (0.0, 0.0, None),  # 12: stop
        (4.03, 2.39, (1.76802, 49.2)),
        (-9.473, 0.15, None),
        (81.986, 0.35, (1.85478, 24.8)),  # 15
        (3.839, d16, None),
        (8.435, 1.47, (1.76802, 49.2)),
        (-8.231, 0.3, (1.95906, 17.5)),
        (-16.551, d19, None),
        (0.0, 0.8, (1.51, 60)),  # 20
        (0.0, 1.1, None),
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
