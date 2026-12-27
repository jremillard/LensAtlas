"""US8085477B2/example-2: zoom lens, 7 elements, 3.213 to 8.496 mm, f/2.8 to 5.05. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (3.2131, 2.8, 38.5, 4.06134, 0.69508, 2.10742, 0.31857),
    2: (5.21317, 3.6183, None, 1.79429, 3.01778, 1.66759, 0.31856),
    3: (8.49616, 5.05, None, 0.49852, 6.0102, 0.79513, 0.31823),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0067, -1.0996e-02, 7.9874e-04, -9.6596e-06),
    2: (-0.234, -1.0294e-03, -9.1702e-03, 1.2784e-03),
    3: (-0.09, -2.1661e-02, -1.7442e-03, 4.614e-04),
    5: (-2.8754, 3.6798e-02, -1.3732e-02, 0.0),
    7: (0.0, -1.0439e-01, 1.5871e-02, -2.0184e-02),
    8: (-0.3013, -3.0387e-02, -2.0499e-03, -1.4035e-03),
    11: (-2.3743, -8.1979e-03, 7.4444e-04, -6.2238e-05),
    12: (-1.7555, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.9285, 0.6, (1.48749, 70.23)),  # 1
        (2.1229, 0.4, (1.63387, 23.38)),
        (2.4985, d3, None),
        (0.0, -0.1006, None),  # 4: stop
        (1.4744, 0.5, (1.53071, 55.69)),  # 5
        (3.6242, 0.1, (1.63387, 23.38)),
        (1.4702, 0.5211, None),
        (2.9167, 0.7, (1.53071, 55.69)),
        (-6.9978, d9, None),
        (-5.5014, 0.9, (1.53071, 55.69)),  # 10
        (-2.2031, d11, None),
        (-2.5245, 0.4, (1.53071, 55.69)),
        (2898.475, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, d15, None),  # 15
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
