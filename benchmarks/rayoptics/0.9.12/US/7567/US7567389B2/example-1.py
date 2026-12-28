"""US7567389B2/example-1: zoom lens, 9 elements, 3.752 to 18.011 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d6, d9, d15, d17, d21
    1: (3.752, 3.5, 38.638, 6.6334, 0.5086, 7.2334, 2.7906, 1.4841, 0.498011),
    2: (8.255, 4.704, 18.454, 3.7479, 3.3941, 4.3479, 1.1873, 5.9728, 0.495927),
    3: (18.011, 6.0, 8.797, 0.4, 6.742, 1.0, 0.824, 9.684, 0.492077),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.9011e-04, -7.6103e-06, 1.9315e-07, -6.9551e-09),
    5: (0.0, -2.6723e-04, -1.3958e-05, 1.8905e-06, -1.0276e-07),
    11: (0.0, -4.3502e-05, 7.5504e-05, -2.527e-05, 1.6564e-06),
    12: (0.0, 5.9535e-04, 3.759e-05, -2.2362e-05, 1.9588e-06),
    15: (0.0, 3.0614e-03, 2.1265e-04, 1.3114e-04, -2.1513e-05),
    16: (0.0, 1.7083e-03, -1.1072e-03, 5.2021e-04, -6.7801e-05),
    17: (0.0, 1.9406e-03, -1.4727e-03, 6.1027e-04, -7.6403e-05),
    18: (0.0, -4.2793e-03, 1.1447e-03, -8.2678e-05, 1.8664e-06),
    19: (0.0, -6.7192e-03, 2.0584e-03, -1.5526e-04, 3.6586e-06),
}  # fmt: skip


def rows(d4, d6, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.386, 0.7, (1.82114, 24.06)),  # 1
        (6.555, 2.7, None),
        (0.0, 8.15, (1.90366, 31.31)),
        (0.0, d4, None),
        (9.374, 1.7, (1.58913, 61.24)),  # 5
        (-12.944, d6, None),
        (-9.859, 0.4, (1.72916, 54.66)),
        (3.8, 1.3, (1.84666, 23.78)),
        (9.14, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (4.582, 1.55, (1.58913, 61.24)),
        (-13.464, 0.35, None),
        (6.918, 1.45, (1.58913, 61.24)),
        (-5.641, 0.6, (1.82114, 24.06)),
        (7.544, d15, None),  # 15
        (17.848, 0.7, (1.53048, 55.72)),
        (4.02, d17, None),
        (-232.064, 1.75, (1.607, 27.1)),
        (-6.097, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
