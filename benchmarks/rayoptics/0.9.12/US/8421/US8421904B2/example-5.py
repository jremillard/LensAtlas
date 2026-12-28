"""US8421904B2/example-5: zoom lens, 7 elements, 5.35 to 25.24 mm, f/1.8 to 7.07. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12, d13
    1: (5.35, 1.8, 36.63, 19.07, 0.3, 1.02, 4.7),
    2: (15.3, 5.0, 16.83, 4.41, 0.05, 0.48, 17.24),
    3: (25.24, 7.07, 10.39, 1.5, -0.2, -0.05, 29.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -2.00199e-04, 4.38478e-06, -4.09465e-08, 1.23737e-10),
    2: (-2.01838, 4.15123e-04, -5.93056e-06, 2.17447e-07, -2.68209e-09),
    6: (-0.337014, -3.29573e-05, -8.25253e-07, 0.0, 0.0),
    7: (21785000.0, 6.09128e-05, -4.64292e-07, 0.0, 0.0),
    12: (151.515, 1.78466e-05, 4.71363e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d5, d12, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19712.592, 0.9, (1.84954, 40.1)),  # 1
        (6.198, 3.12, None),
        (13.653, 1.75, (1.92286, 18.9)),
        (32.321, d4, None),
        (0.0, d5, None),  # 5
        (7.421, 2.5, (1.7433, 49.3)),
        (21506.64, 0.2, None),
        (5.528, 2.2, (1.4586, 90.2)),
        (29.152, 0.5, (2.0033, 28.3)),
        (4.076, 1.36, None),  # 10
        (12.158, 1.7, (1.6935, 53.2)),
        (-40.155, d12, None),
        (0.0, d13, None),  # 13: stop
        (18.733, 1.7, (1.6968, 55.5)),
        (1382.499, 2.4, None),  # 15
        (0.0, 1.05, (1.51633, 64.1)),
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
