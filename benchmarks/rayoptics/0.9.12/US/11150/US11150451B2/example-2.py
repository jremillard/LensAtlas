"""US11150451B2/example-2: zoom lens, 14 elements, 51.5 to 242.51 mm, f/4.49 to 6.35. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d26
    1: (51.5, 4.49, 16.0, 2.003, 26.003, 21.26, 19.520722),
    2: (147.0, 5.33, 5.5, 30.544, 9.906, 10.791, 41.599481),
    3: (242.51, 6.35, 3.4, 36.912, 1.75, 2.282, 68.628891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.36136e-06, -2.03409e-09, 1.41855e-11, -1.07528e-13),
}  # fmt: skip


def rows(d5, d12, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.13584, 4.009, (1.5168, 63.9)),  # 1
        (169.41882, 0.15, None),
        (58.78287, 2.0, (1.90004, 36.3)),
        (35.74722, 7.264, (1.49782, 82.6)),
        (-369.04726, d5, None),  # 5
        (129.61183, 1.5, (1.48749, 70.3)),
        (44.54195, 5.235, None),
        (-87.39254, 1.5, (1.82128, 39.3)),
        (72.6304, 2.572, None),
        (-48.97929, 1.5, (1.755, 52.3)),  # 10
        (47.83568, 3.376, (1.80809, 22.7)),
        (-113.72334, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (28.0, 3.189, (1.59201, 67)),
        (83.02809, 0.15, None),  # 15
        (36.24963, 3.196, (1.49289, 69.9)),
        (264.57441, 12.166, None),
        (232.65896, 1.5, (2.001, 29.1)),
        (21.43772, 3.929, (1.49782, 82.6)),
        (-55.47598, 2.145, None),  # 20
        (75.79063, 2.613, (1.83238, 31.6)),
        (-129.42011, d22, None),
        (-64.66082, 2.812, (1.80809, 22.7)),
        (-30.79887, 3.516, None),
        (-26.32863, 1.5, (1.76127, 51.3)),  # 25
        (100.0, d26, None),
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
