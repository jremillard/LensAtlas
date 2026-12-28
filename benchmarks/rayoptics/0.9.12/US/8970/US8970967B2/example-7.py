"""US8970967B2/example-7: zoom lens, 6 elements, 22.1 to 46.19 mm, f/3.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d5, d12
    1: (22.1, 3.6, 31.72, 18.95, 28.16),
    2: (34.22, 4.59, 21.76, 6.74, 36.68),
    3: (46.19, 5.6, 16.48, 0.97, 45.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.43089e-05, -3.93339e-07, 3.2489e-09, -6.97561e-11),
    12: (0.0, 1.47371e-04, -1.81007e-06, 1.79631e-07, -3.43776e-09),
}  # fmt: skip


def rows(d5, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.239, 1.05, (1.6968, 55.5)),  # 1
        (13.032, 0.1, (1.67271, 16.7)),
        (10.686, 3.1, None),
        (14.676, 2.1, (1.80809, 22.8)),
        (25.276, d5, None),  # 5
        (13.575, 2.4, (1.6968, 55.5)),
        (-66.124, 1.05, None),
        (0.0, 1.05, None),  # 8: stop
        (-34.745, 1.2, (1.92286, 18.9)),
        (-10295.023, 4.8, None),  # 10
        (-49.447, 1.8, (1.59201, 67)),
        (-31.525, d12, None),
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
