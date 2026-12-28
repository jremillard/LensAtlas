"""US8421904B2/example-4: zoom lens, 7 elements, 5.36 to 25.24 mm, f/1.8 to 6.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12
    1: (5.36, 1.8, 36.6, 16.13, 4.0, 4.57),
    2: (15.3, 5.0, 16.83, 2.82, 1.9, 16.66),
    3: (25.24, 6.08, 10.39, 1.65, -0.2, 28.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.57884e-04, 3.9999e-06, -4.60508e-08, 1.91636e-10),
    2: (-2.11313, 4.29499e-04, -3.53813e-06, 1.22486e-07, -1.73905e-09),
    6: (-0.29294, -5.0072e-05, -2.0923e-06, 0.0, 0.0),
    7: (8112820.0, 6.57682e-05, -9.86821e-07, 0.0, 0.0),
    12: (154.107, -6.97739e-05, -1.03987e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.9, (1.84954, 40.1)),  # 1
        (6.466, 3.05, None),
        (13.812, 1.75, (1.92286, 18.9)),
        (32.567, d4, None),
        (0.0, d5, None),  # 5: stop
        (7.326, 2.5, (1.7433, 49.3)),
        (12926.791, 0.2, None),
        (5.59, 2.05, (1.4586, 90.2)),
        (23.95, 0.5, (2.0033, 28.3)),
        (4.043, 1.25, None),  # 10
        (12.841, 1.7, (1.6935, 53.2)),
        (-41.318, d12, None),
        (21.428, 1.7, (1.6968, 55.5)),
        (-291.759, 3.55, None),
        (0.0, 1.05, (1.51633, 64.1)),  # 15
        (0.0, 0.5, None),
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
