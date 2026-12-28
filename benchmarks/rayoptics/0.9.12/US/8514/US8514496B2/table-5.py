"""US8514496B2/table-5: zoom lens, 14 elements, 18.61 to 131.27 mm, f/3.6 to 5.77. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.61, 3.6, 38.44, 2.376, 19.328, 7.235, 36.831193),
    2: (70.04, 5.19, 11.16, 32.17, 6.635, 2.596, 60.739264),
    3: (131.27, 5.77, 6.04, 43.348, 1.98, 2.102, 69.33159),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.996e-05, -9.705e-08, 3.359e-10, -3.629e-13),
    26: (0.0, 4.561e-05, 1.617e-07, 4.136e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (132.353, 1.8, (1.84666, 23.8)),  # 1
        (59.717, 7.769, (1.5168, 64.2)),
        (-508.034, 0.15, None),
        (50.408, 5.051, (1.7725, 49.6)),
        (153.947, d5, None),  # 5
        (445.617, 0.2, (1.52972, 42.7)),
        (137.322, 1.25, (1.83481, 42.7)),
        (12.602, 5.403, None),
        (-37.692, 1.22, (1.83481, 42.7)),
        (49.0, 0.5, None),  # 10
        (29.241, 3.678, (1.84666, 23.8)),
        (-29.241, 0.726, None),
        (-19.166, 1.25, (1.7725, 49.6)),
        (-113.209, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (57.543, 2.279, (1.48749, 70.4)),
        (-57.543, 0.5, None),
        (23.413, 3.731, (1.48749, 70.4)),
        (-118.753, 0.598, None),
        (-38.149, 1.3, (1.70154, 41.2)),  # 20
        (293.464, d21, None),
        (21.643, 4.31, (1.497, 81.6)),
        (-46.908, 2.672, None),
        (-289.027, 1.5, (1.8045, 39.6)),
        (14.753, 4.298, (1.58913, 61.2)),  # 25
        (-130.439, d26, None),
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
