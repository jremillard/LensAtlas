"""US12572001B2/embodiment-4: zoom lens, 12 elements, 16 to 29.17 mm, f/4.6 to 5.66. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d12, d17, d19, d21, d23
    1: (16.0, 4.6, 48.58, 22.55, 4.71, 2.26, 5.43, 7.84, 13.04),
    2: (20.22, 4.97, 45.05, 12.93, 4.81, 2.44, 4.78, 7.24, 19.2),
    3: (29.17, 5.66, 36.57, 1.2, 4.91, 3.69, 3.15, 4.07, 30.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, 6.79219e-05, 1.06797e-07, 1.34694e-09, -5.68552e-12),
}  # fmt: skip


def rows(d8, d12, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.925, 1.8, (2.0509, 26.9)),  # 1
        (21.334, 4.87, None),
        (79.995, 1.4, (1.95375, 32.3)),
        (24.034, 4.47, None),
        (-91.221, 1.3, (1.497, 81.5)),  # 5
        (31.289, 2.0, None),
        (59.784, 3.91, (1.82097, 22.5)),
        (-85.008, d8, None),
        (100.0, 1.0, (1.6398, 34.5)),
        (20.0, 2.47, (1.88645, 38.8)),  # 10
        (-90.366, 3.0, None),
        (0.0, d12, None),  # 12: stop
        (15.735, 3.66, (1.52647, 69.8)),
        (-17.484, 0.59, None),
        (-16.171, 1.0, (1.90043, 37.4)),  # 15
        (44.055, 5.1, (1.497, 81.5)),
        (-13.352, d17, None),
        (-14.286, 1.1, (1.87587, 39.9)),
        (-74.875, d19, None),
        (5903.921, 2.85, (1.497, 81.5)),  # 20
        (-33.757, d21, None),
        (-98.558, 3.58, (1.804, 46.5)),
        (-45.0, d23, None),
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
