"""US8582212B2/example-2-1: zoom lens, 8 elements, 14.285 to 41.09 mm, f/3.64 to 5.8. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.285, 3.64, 40.84, 28.665, 2.0, 6.796),
    2: (24.237, 4.5, None, 11.68, 4.542, 13.962),
    3: (41.09, 5.8, None, 3.233, 5.021, 33.612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-351.3695, 5.6281e-05, -1.5969e-07, 1.6724e-09, -1.7698e-11),
    4: (6.5165, 1.393e-05, -2.5816e-07, 2.5151e-11, -2.2224e-11),
    8: (0.0, -5.3759e-05, -6.4826e-07, 1.4027e-08, -4.0383e-10),
    9: (0.0, 4.2907e-05, -5.0492e-07, 7.7123e-09, -3.2023e-10),
    14: (539.3619, 9.0888e-06, -1.3901e-07, 4.0463e-08, -5.3585e-10),
    15: (-6.907, 7.6097e-05, -2.7093e-07, 3.8636e-08, -5.2598e-10),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.221, 1.8, (1.7725, 49.6)),  # 1
        (12.156, 4.833, None),
        (596.814, 2.0, (1.52542, 55.78)),
        (38.298, 1.66, None),
        (22.269, 2.24, (1.84666, 23.78)),  # 5
        (44.102, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (17.075, 3.623, (1.58313, 59.46)),
        (-36.072, 2.69, None),
        (69.903, 1.194, (1.80518, 25.42)),  # 10
        (18.154, 1.204, None),
        (0.0, 3.197, (1.497, 81.54)),
        (-13.7, d13, None),
        (-2946.455, 1.779, (1.52542, 55.78)),
        (25.052, d15, None),  # 15
        (-115.378, 3.32, (1.48749, 70.23)),
        (-35.511, 15.907, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
