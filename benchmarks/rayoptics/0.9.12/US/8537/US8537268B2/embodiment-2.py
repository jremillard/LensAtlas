"""US8537268B2/embodiment-2: zoom lens, 8 elements, 4.64 to 10.299 mm, f/2.07 to 2.63. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14, d16, d18
    1: (4.6399, 2.07, 49.4321, 23.717, 2.0017, 5.0003, 2.55, 0.881381),
    2: (6.9129, 2.29, None, 11.5906, 1.9854, 6.3431, 3.5045, 0.887151),
    3: (10.2992, 2.63, None, 3.467, 1.4553, 8.1913, 5.1991, 0.874544),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.889541, 3.99666e-05, 1.70635e-07, 7.94855e-09, -1.19853e-11, 0.0),
    3: (0.0, -2.98869e-05, 0.0, 0.0, 0.0, 0.0),
    6: (-0.558335, 1.94814e-06, -1.25348e-06, -1.13996e-09, 3.40693e-10, 0.0),
    11: (0.0, -3.87944e-04, 8.43364e-08, -6.23411e-08, 5.24843e-10, 0.0),
    15: (0.0, -7.19125e-05, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 1.04407e-05, 7.96592e-06, -8.57725e-07, 3.18421e-08, -4.36684e-10),
}  # fmt: skip


def rows(d4, d10, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.729, 1.915, (1.68966, 53)),  # 1
        (6.506, 5.548, None),
        (12.445, 1.668, (1.99537, 20.7)),
        (16.85, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (10.151, 1.404, (1.8047, 41)),
        (50.08, 1.018, None),
        (20.766, 1.376, (1.835, 43)),
        (-135.524, 0.4, (1.80518, 25.5)),
        (8.58, d10, None),  # 10
        (8.135, 2.596, (1.68863, 52.8)),
        (-20.122, 0.3, None),
        (16.023, 0.724, (1.72825, 28.3)),
        (6.262, d14, None),
        (12.028, 2.082, (1.51443, 63.3)),  # 15
        (257.773, d16, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d18, None),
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
