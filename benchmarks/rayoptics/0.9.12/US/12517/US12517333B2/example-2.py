"""US12517333B2/example-2: zoom lens, 8 elements, 24.72 to 48.52 mm, f/4.64 to 6.49. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d13, d16, d18
    1: (24.72, 4.64, 36.09, 30.74, 7.26, 11.25, 16.96),
    2: (36.55, 5.88, 28.56, 11.26, 7.81, 10.7, 26.55),
    3: (48.52, 6.49, 23.01, 1.09, 8.06, 10.44, 36.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.74257e-06, -2.46696e-09, 7.75729e-11, -3.31377e-13, 8.09051e-16),
    17: (0.0, -8.76708e-05, 1.10417e-07, 2.08926e-09, -3.00779e-11, 1.05365e-13),
    18: (0.0, -8.0541e-05, 2.07802e-07, 2.03128e-10, -8.66422e-12, 2.90115e-14),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (194.836, 1.4, (1.63854, 55.4)),  # 1
        (19.216, 7.45, None),
        (97.731, 3.3, (1.5311, 55.9)),
        (50.481, 0.15, None),
        (25.378, 3.36, (1.74077, 27.8)),  # 5
        (40.484, d6, None),
        (28.994, 1.78, (1.95375, 32.3)),
        (-2837.037, 4.32, None),
        (-36.87, 0.55, (1.8081, 22.8)),
        (26.363, 0.35, None),  # 10
        (61.033, 1.82, (1.8515, 40.8)),
        (-30.9, 2.06, None),
        (0.0, d13, None),  # 13: stop
        (0.0, 9.45, None),
        (-87.219, 2.77, (1.48749, 70.2)),  # 15
        (-22.88, d16, None),
        (-140.744, 3.55, (1.5311, 55.9)),
        (244.765, d18, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
