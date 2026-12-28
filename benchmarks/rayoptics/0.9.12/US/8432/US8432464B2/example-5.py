"""US8432464B2/example-5: zoom lens, 12 elements, 4.51 to 47.47 mm, f/4.06 to 6.91. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d23
    1: (4.51, 4.06, 43.73, 0.5, 12.01, 5.57, 9.2, 3.1),
    2: (20.64, 6.43, None, 8.06, 4.45, 0.72, 9.11, 8.05),
    3: (47.47, 6.91, None, 11.51, 1.0, 1.81, 2.0, 14.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-4.467, 3.98813e-04, -1.9595e-06, 2.03574e-08),
    5: (-3.0, -6.56079e-05, 2.46571e-07, -1.38942e-09),
    6: (0.972, 2.46615e-05, 1.53622e-07, 2.91381e-10),
    9: (0.0, 3.2583e-05, 0.0, 0.0),
    10: (0.0, -7.11565e-04, -1.51397e-05, 0.0),
    15: (0.0, -1.68543e-04, -5.0302e-06, 0.0),
    20: (0.0, -4.30833e-04, 0.0, 0.0),
    21: (0.0, 3.3258e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.398, 0.6, (1.84666, 23.78)),  # 1
        (11.375, 2.73, None),
        (0.0, 11.97, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (17.538, 3.1, (1.497, 81.54)),  # 5
        (-16.212, 0.2, None),
        (54.024, 2.2, (1.72916, 54.68)),
        (-31.666, d8, None),
        (-15.838, 0.4, (1.76802, 49.24)),
        (6.324, 1.3, None),  # 10
        (-44.612, 0.5, (1.883, 40.76)),
        (9.045, 1.72, (1.94595, 17.98)),
        (-253.761, d13, None),
        (0.0, 0.6, None),  # 14: stop
        (8.848, 1.45, (1.58313, 59.38)),  # 15
        (20.952, d16, None),
        (17.087, 2.92, (1.497, 81.54)),
        (-9.42, 0.5, (1.90366, 31.32)),
        (45.271, 0.2, None),
        (15.563, 2.6, (1.5318, 56)),  # 20
        (-7.16, d21, None),
        (24.424, 1.1, (1.90259, 32.5)),
        (6.259, d23, None),
        (10.011, 2.83, (1.53071, 55.6)),
        (-21.389, 0.15, None),  # 25
        (0.0, 0.42, (1.5488, 67)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl / 1.51633
    # From surface 25, with the plates and the glass before the image as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl / 1.51633 + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
