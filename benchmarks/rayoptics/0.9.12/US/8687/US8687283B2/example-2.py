"""US8687283B2/example-2: zoom lens, 12 elements, 5.2 to 66.35 mm, f/3.07 to 6.35. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d25
    1: (5.2, 3.07, 33.54, 0.5, 17.05, 0.83, 2.69, 7.63),
    2: (23.36, 4.94, 8.4, 9.57, 3.43, 14.44, 3.81, 6.5),
    3: (66.35, 6.35, 2.98, 15.41, 0.3, 17.57, 9.1, 1.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.142262, -5.30387e-05, -3.49821e-06, -4.89416e-08, 1.11079e-08),
    14: (-0.173657, -4.02661e-05, -1.12563e-06, 1.77782e-08, 0.0),
    15: (17.6223, 7.94322e-05, 0.0, 0.0, 0.0),
    24: (0.0, -1.62823e-04, 5.7322e-08, -1.50667e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.134, 1.1, (1.84666, 23.8)),  # 1
        (21.087, 4.24, (1.497, 81.5)),
        (-4957.011, 0.1, None),
        (20.999, 2.69, (1.713, 53.9)),
        (91.593, d5, None),  # 5
        (76.557, 1.05, (1.85135, 40.1)),
        (6.734, 2.87, None),
        (-12.636, 0.6, (1.883, 40.8)),
        (10.638, 0.42, None),
        (11.91, 1.81, (1.94595, 18)),  # 10
        (-85.156, 0.8, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, d13, None),
        (9.166, 3.19, (1.55332, 71.7)),
        (-80.894, 1.0, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (11.303, 0.6, (1.84666, 23.8)),
        (7.527, 1.72, None),
        (14.004, 3.5, (1.51742, 52.4)),
        (-8.773, 0.6, (1.8061, 33.3)),  # 20
        (-18.354, d21, None),
        (-44.473, 0.7, (1.7725, 49.6)),
        (15.525, d23, None),
        (10.526, 4.04, (1.48749, 70.2)),
        (-17.054, d25, None),  # 25
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 4.0, None),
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
