"""US9678408B2/example-1: zoom lens, 11 elements, 9 to 42.68 mm, f/2.06 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d16, d18, d20, d22
    1: (9.0, 2.06, 35.71, 0.31, 12.31, 6.83, 2.48, 3.36, 4.64, 3.0),
    2: (22.58, 3.09, 18.73, 10.9, 1.65, 4.03, 1.75, 4.09, 5.27, 10.18),
    3: (42.68, 4.12, 10.47, 18.52, 0.7, 1.23, 1.17, 5.02, 14.56, 8.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.10955e-07, -1.3669e-07, -5.98879e-09, 4.89476e-11),
    11: (0.0, -8.03559e-05, 2.21434e-07, 0.0, 0.0),
    12: (0.0, 1.11462e-05, 4.7815e-07, 1.96917e-09, -1.63267e-11),
    20: (0.0, 9.17733e-05, 4.10444e-07, -2.09626e-08, 2.23093e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.308, 0.75, (1.94595, 18)),  # 1
        (27.205, 2.91, (1.8042, 46.5)),
        (172.941, d3, None),
        (123.444, 0.67, (1.7725, 49.6)),
        (9.747, 5.49, None),  # 5
        (-18.661, 0.4, (1.76802, 49.2)),
        (261.996, 0.12, None),
        (54.636, 1.15, (1.95906, 17.5)),
        (-95.03, d9, None),
        (0.0, d10, None),  # 10: stop
        (13.563, 2.97, (1.76802, 49.2)),
        (-60.092, 0.1, None),
        (14.068, 1.95, (1.83481, 42.7)),
        (74.969, 0.45, (1.85478, 24.8)),
        (8.737, 2.6, None),  # 15
        (0.0, d16, None),
        (15.255, 4.55, (1.497, 81.5)),
        (-12.697, d18, None),
        (-10.432, 0.4, (1.75521, 52.4)),
        (96.817, d20, None),  # 20
        (23.816, 2.94, (1.61469, 52.8)),
        (-63.096, d22, None),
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
