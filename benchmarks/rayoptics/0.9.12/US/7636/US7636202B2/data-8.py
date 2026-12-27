"""US7636202B2/data-8: zoom lens, 6 elements, 4.9 to 14.16 mm, f/3.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (4.9, 3.5, 41.71, 11.52, 2.37, 4.36),
    2: (9.97, 4.78, None, 3.38, 3.31, 7.65),
    3: (14.16, 5.8, None, 0.95, 3.63, 10.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.499, 5.91222e-05, -8.72039e-07, 9.67999e-09, -2.20434e-08),
    6: (-0.6, 1.74918e-03, 6.12367e-05, 1.39082e-05, -7.25135e-08),
    9: (0.0, 8.6255e-03, 6.77041e-04, 1.92629e-04, 1.93182e-05),
    10: (0.0, -6.01806e-06, 2.0664e-04, 1.45236e-05, 2.75747e-06),
    11: (0.0, 1.8877e-09, 1.61596e-04, 4.63746e-06, 4.35434e-06),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.01, 1.0, (1.8061, 40.92)),  # 1
        (4.112, 1.31, None),
        (6.467, 2.4, (1.8081, 22.76)),
        (14.808, d4, None),
        (0.0, -0.45, None),  # 5: stop
        (3.564, 1.3, (1.7432, 49.34)),
        (-1031719.443, 0.5, (1.69895, 30.13)),
        (3.002, 1.3, (1.51633, 64.14)),
        (7.168, d9, None),
        (15.178, 1.0, (1.52511, 56.23)),  # 10
        (-93.662, d11, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 15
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
