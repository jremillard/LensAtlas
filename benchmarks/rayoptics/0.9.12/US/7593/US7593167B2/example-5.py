"""US7593167B2/example-5: zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.87 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.8, 2.87, 38.3, 16.69, 6.77, 1.3),
    2: (11.5, 3.95, None, 6.44, 6.98, 5.4),
    3: (22.2, 6.0, None, 1.5, 6.99, 13.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.53177e-04, 3.25017e-05, -8.64611e-07, 8.14308e-09),
    2: (0.0, -1.03578e-03, 2.37354e-05, -4.40077e-07, -2.03801e-08),
    6: (-0.246, -1.98445e-04, -1.40006e-05, 1.28259e-06, 0.0),
    9: (13.738, 1.07699e-03, 1.12355e-05, 1.16855e-06, 6.4667e-07),
    10: (-0.461, -7.07395e-04, -5.05995e-05, -6.19626e-07, -1.06047e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-113.961, 0.7, (1.883, 40.76)),  # 1
        (5.94, 1.65, None),
        (10.858, 1.73, (1.84666, 23.78)),
        (50.171, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.509, 2.4, (1.51633, 64.14)),
        (10.1, 0.54, (1.90366, 31.32)),
        (3.983, 2.15, (1.62263, 58.16)),
        (-24.449, d9, None),
        (-3.808, 1.0, (1.497, 81.54)),  # 10
        (-5.865, d11, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.58, None),  # 15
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
