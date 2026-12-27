"""US9588324B2/example-9: zoom lens, 12 elements, 12.2 to 35.14 mm, f/1.8 to 2.42. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d7, d9, d18, d22
    1: (12.2, 1.8, 40.0, 0.5, 6.68, 8.36, 6.81, 0.5),
    2: (20.7, 2.2, None, 10.19, 4.48, 4.46, 4.68, 7.77),
    3: (35.14, 2.42, None, 15.03, 3.5, 0.85, 2.23, 20.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 7.07752e-06, -1.37255e-08, -1.48761e-11),
    4: (0.0, 1.81161e-06, 7.45026e-08, 0.0),
    8: (0.0, 1.87518e-05, 9.16393e-08, 0.0),
    11: (0.0, -5.56716e-06, 2.79877e-08, -4.45588e-11),
    12: (0.0, 2.98246e-05, -1.94313e-08, 0.0),
    18: (0.0, 8.01803e-05, 1.45857e-07, 9.9859e-10),
    22: (0.0, -4.46427e-05, -2.33168e-08, 0.0),
}  # fmt: skip


def rows(d2, d7, d9, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.584, 5.45, (1.497, 81.61)),  # 1
        (337.853, d2, None),
        (95.496, 0.7, (1.85135, 40.1)),
        (12.588, 7.63, None),
        (-34.254, 0.7, (1.83481, 42.71)),  # 5
        (-972.836, 2.29, (1.94595, 17.98)),
        (-32.533, d7, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.171, d9, None),
        (0.0, 1.2, None),  # 10: stop
        (21.932, 6.55, (1.7432, 49.34)),
        (-31.482, 0.5, None),
        (16.592, 7.0, (1.497, 81.61)),
        (-21.663, 0.7, (1.84666, 23.78)),
        (86.054, 2.0, None),  # 15
        (-4928.515, 0.7, (1.85135, 40.1)),
        (11.226, 7.0, (1.58313, 59.38)),
        (-20.445, d18, None),
        (-43.014, 3.25, (1.92286, 20.88)),
        (-17.608, 1.85, None),  # 20
        (-13.818, 0.8, (1.85135, 40.1)),
        (-56.995, d22, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
