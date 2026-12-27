"""US8031410B2/example-1: zoom lens, 7 elements, 5 to 21.74 mm, f/2.84 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (5.0, 2.84, 42.52, 16.91, 6.35, 0.75),
    2: (11.5, 4.09, None, 4.67, 6.76, 5.19),
    3: (21.74, 6.0, None, 0.1, 7.54, 11.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.87813e-04, 2.47626e-05, -6.27904e-07, 4.8446e-09),
    2: (0.0, -1.04797e-03, 2.14391e-05, 3.92387e-07, -4.18151e-08),
    3: (0.0, -8.7478e-04, 0.0, 0.0, 0.0),
    4: (0.0, -7.87833e-04, 0.0, 0.0, 0.0),
    6: (-0.361, -3.40502e-04, 5.75448e-06, -2.15507e-07, 0.0),
    12: (-0.348, -7.14649e-04, -2.6968e-05, -6.73354e-06, 5.90625e-07),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-500.0, 0.7, (1.85135, 40.1)),  # 1
        (5.921, 1.9, None),
        (17.188, 1.73, (2.1022, 16.8)),
        (67.084, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (5.295, 2.4, (1.51633, 64.14)),
        (21.396, 0.5, (1.90366, 31.32)),
        (4.929, 2.15, (1.56883, 56.36)),
        (-24.678, 0.1, None),
        (11.351, 1.57, (1.497, 81.54)),  # 10
        (-51.004, d11, None),
        (-3.4, 1.0, (1.497, 81.54)),
        (-5.582, d13, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
