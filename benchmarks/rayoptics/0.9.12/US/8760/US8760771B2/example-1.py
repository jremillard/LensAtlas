"""US8760771B2/example-1: zoom lens, 15 elements, 18.6 to 130.5 mm, f/3.48 to 5.88. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d26, d28
    1: (18.6, 3.48, 36.29, 0.9, 26.18, 2.83, 7.09, 4.8, 35.611066),
    2: (51.0, 4.84, 14.99, 21.92, 6.7, 4.19, 5.73, 2.15, 56.386092),
    3: (130.5, 5.88, 5.98, 42.41, 1.5, 8.87, 1.05, 1.5, 71.524645),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, -2.62044e-05, 2.02686e-09, -4.13481e-11, -7.33645e-12, 7.19025e-14),
}  # fmt: skip


def rows(d6, d13, d15, d17, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (111.698, 2.0, (1.84666, 23.9)),
        (55.37, 7.65, (1.497, 81.5)),
        (3384.032, 0.15, None),
        (53.774, 6.23, (1.66672, 48.3)),  # 5
        (295.614, d6, None),
        (152.605, 1.45, (1.91082, 35.3)),
        (15.649, 7.3, None),
        (-48.289, 1.2, (1.7725, 49.6)),
        (64.582, 0.29, None),  # 10
        (31.507, 6.72, (1.84666, 23.8)),
        (-34.468, 1.1, (1.7725, 49.6)),
        (145.612, d13, None),
        (87.716, 1.95, (1.78472, 25.7)),
        (-58.571, d15, None),  # 15
        (-34.608, 0.7, (1.90366, 31.3)),
        (579.002, d17, None),
        (22.161, 4.0, (1.60311, 60.6)),
        (-55.101, 1.61, None),
        (0.0, 3.3, None),  # 20: stop
        (30.44, 4.91, (1.60311, 60.6)),
        (-17.452, 0.75, (1.84666, 23.8)),
        (-494.346, 3.07, None),
        (-24.672, 0.7, (1.8, 29.8)),
        (13.389, 2.54, (1.84666, 23.8)),  # 25
        (53.386, d26, None),
        (94.305, 3.99, (1.68893, 31.1)),
        (-27.4, d28, None),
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
