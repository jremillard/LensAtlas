"""US8873158B2/embodiment-4: zoom lens, 6 elements, 4.43 to 21 mm, f/2.66 to 6.01. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.43, 2.66, 42.54, 13.71, 3.78, 3.78),
    2: (10.96, 4.49, 19.87, 3.58, 11.3, 3.59),
    3: (21.0, 6.01, 10.47, 0.3, 22.58, 3.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.60738, -2.51609e-04, 3.30714e-06, 2.76967e-08, -2.09909e-10, -8.28712e-12),
    2: (-0.958544, 1.13637e-04, -3.36396e-06, -6.19198e-08, 3.35657e-08, -7.26049e-10),
    5: (-0.551061, 2.56388e-04, 7.94199e-07, 2.16781e-06, -1.77496e-07, 0.0),
    8: (-39.6218, 1.23838e-03, -6.66587e-05, -2.1545e-05, 6.59771e-06, 0.0),
    9: (-4.23984, -3.06864e-04, 9.6064e-05, -3.20785e-05, 6.66292e-06, 0.0),
    11: (10.609, 1.1068e-04, 5.9435e-07, -2.71313e-07, 0.0, 0.0),
    12: (-109.268, -4.06311e-04, 2.57025e-05, -7.4134e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.823, 0.7, (1.85135, 40.1)),  # 1
        (4.942, 1.57, None),
        (8.165, 1.6, (2.14352, 17.8)),
        (12.516, d4, None),
        (4.276, 2.0, (1.85135, 40.1)),  # 5
        (-69.577, 0.5, (1.84666, 23.9)),
        (3.93, 0.86, None),
        (14.422, 1.3, (1.6935, 53.2)),
        (-13.292, 0.5, None),
        (0.0, d10, None),  # 10: stop
        (32.703, 1.4, (1.58313, 59.4)),
        (-25.889, d12, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 0.52, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
