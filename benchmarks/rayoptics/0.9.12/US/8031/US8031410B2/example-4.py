"""US8031410B2/example-4: zoom lens, 6 elements, 5 to 21.74 mm, f/2.82 to 6. RayOptics 0.9.12.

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
    1: (5.0, 2.82, 42.215, 19.26, 6.57, 1.59),
    2: (11.5, 4.05, None, 6.23, 6.87, 6.58),
    3: (21.74, 6.0, None, 1.5, 7.25, 14.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.54677e-04, 3.5273e-05, -8.75691e-07, 6.80601e-09),
    2: (0.0, -1.07615e-03, 3.88899e-05, 8.22463e-07, -6.49599e-08),
    3: (0.0, -4.41705e-04, 1.51983e-05, 3.99161e-08, -1.42829e-09),
    4: (0.0, -3.35156e-04, 1.06471e-05, -7.58852e-08, 9.34243e-10),
    6: (-0.343, -2.33902e-04, -2.45066e-06, 8.94586e-07, 0.0),
    9: (12.523, 1.04221e-03, 2.99909e-05, -6.60241e-07, 4.57366e-07),
    10: (-0.445, -8.04839e-04, -5.12295e-05, -1.58345e-06, -2.72685e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-210.382, 0.7, (1.883, 40.76)),  # 1
        (5.789, 1.7, None),
        (10.45, 1.73, (2.0196, 21.5)),
        (25.332, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.601, 2.4, (1.51633, 64.14)),
        (12.564, 0.5, (1.90366, 31.32)),
        (4.208, 2.15, (1.60738, 56.81)),
        (-15.782, d9, None),
        (-3.732, 1.0, (1.497, 81.54)),  # 10
        (-5.294, d11, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),  # 15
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
