"""US8154648B2/example-3: zoom lens, 8 elements, 4.86 to 22.48 mm, f/2.86 to 6.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.86, 2.86, 42.25, 16.14, 3.04, 2.66),
    2: (11.73, 4.86, None, 4.68, 10.58, 1.87),
    3: (22.48, 6.02, None, 0.2, 20.84, 2.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.40995e-04, -5.13343e-06, 3.3571e-08, 0.0),
    2: (0.0, -3.33261e-05, -5.81602e-06, -6.03232e-08, 0.0),
    4: (0.0, 9.48874e-05, 1.76986e-06, -4.31922e-08, 0.0),
    5: (0.0, -1.44419e-04, -5.5981e-07, 7.06727e-06, 0.0),
    6: (0.0, 9.35523e-04, 2.05726e-05, 1.32121e-05, 0.0),
    13: (0.0, 7.29618e-05, -1.48545e-04, 7.20359e-06, 1.15579e-10),
    14: (0.0, 1.45067e-03, -1.84082e-04, 6.92278e-06, 4.71448e-08),
    15: (0.0, 2.66399e-03, -3.80171e-04, 1.55021e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-29.659, 0.85, (1.85135, 40.1)),  # 1
        (7.252, 1.94, None),
        (10.47, 1.75, (2.00178, 19.3)),
        (21.675, d4, None),
        (4.836, 1.88, (1.58313, 59.38)),  # 5
        (27.362, 0.1, None),
        (8.675, 1.44, (1.883, 40.76)),
        (27.723, 0.6, (1.84666, 23.78)),
        (4.076, 0.6, None),
        (9.821, 1.09, (1.65412, 39.68)),  # 10
        (-75.537, 0.3, None),
        (0.0, d12, None),  # 12: stop
        (-16.273, 1.83, (1.55332, 71.68)),
        (-6.109, d14, None),
        (-7.355, 0.85, (1.5254, 56.25)),  # 15
        (-15.794, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
