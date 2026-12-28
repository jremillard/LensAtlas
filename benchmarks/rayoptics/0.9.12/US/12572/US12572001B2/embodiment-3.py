"""US12572001B2/embodiment-3: zoom lens, 13 elements, 9.97 to 14.64 mm, f/3.5 to 4.23. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22, d24
    1: (9.97, 3.5, 49.63, 10.09, 1.44, 5.42, 0.99, 10.06),
    2: (12.66, 3.94, 44.83, 4.76, 2.18, 4.68, 3.0, 12.25),
    3: (14.64, 4.23, 41.54, 1.89, 2.76, 4.11, 4.0, 14.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -1.91538e-04, 5.07567e-06, -8.17417e-08, 5.32571e-10),
    22: (0.0, -6.30674e-05, 4.22634e-06, -5.18522e-08, 2.90202e-10),
}  # fmt: skip


def rows(d9, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.248, 2.62, (1.51633, 64.1)),  # 1
        (140.0, 0.15, None),
        (26.292, 0.8, (1.90043, 37.4)),
        (10.697, 3.2, None),
        (60.521, 0.8, (1.95375, 32.3)),  # 5
        (10.056, 3.71, None),
        (-25.717, 0.8, (1.497, 81.5)),
        (14.607, 4.06, (1.90366, 31.3)),
        (-55.225, d9, None),
        (-101.139, 2.2, (1.48749, 70.2)),  # 10
        (-21.879, 2.89, None),
        (0.0, 1.75, None),  # 12: stop
        (13.538, 5.13, (1.48749, 70.2)),
        (-10.601, 1.0, (1.7725, 49.6)),
        (-22.35, 3.58, None),  # 15
        (20.04, 0.7, (1.90043, 37.4)),
        (8.853, 4.71, (1.497, 81.5)),
        (-21.1, d18, None),
        (-19.295, 0.7, (1.91082, 35.3)),
        (-100.891, d20, None),  # 20
        (-24.999, 1.5, (1.5311, 55.9)),
        (-26.775, d22, None),
        (-182.094, 4.42, (1.60311, 60.6)),
        (-22.0, d24, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
