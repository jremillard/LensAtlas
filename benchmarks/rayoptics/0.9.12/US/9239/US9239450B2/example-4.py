"""US9239450B2/example-4: zoom lens, 11 elements, 4.02 to 27.19 mm, f/2.88 to 3.18. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d13, d15
    1: (4.02, 2.88, 33.24, 1.07, 18.41, 3.0, 1.21),
    2: (8.06, 3.04, 16.25, 9.02, 10.46, 2.49, 1.72),
    3: (27.19, 3.18, 3.79, 18.73, 0.75, 2.06, 2.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.496355, -4.23131e-04, 3.9521e-07, -1.9988e-07),
    15: (-9.13571, 4.03772e-04, 6.01677e-06, 8.53314e-07),
    16: (248.49, 1.83299e-04, -2.27922e-05, 1.20584e-05),
    17: (-0.419812, -2.15403e-04, 6.62333e-06, 7.81993e-06),
}  # fmt: skip


def rows(d5, d10, d13, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.272, 1.19, (1.92286, 18.9)),  # 1
        (21.883, 3.17, (1.713, 53.9)),
        (74.166, 0.17, None),
        (25.034, 2.23, (1.883, 40.8)),
        (69.463, d5, None),  # 5
        (489.519, 0.68, (2.001, 29.1)),
        (8.354, 2.88, None),
        (-36.02, 0.56, (1.70154, 41.2)),
        (9.759, 2.38, (1.94595, 18)),
        (49.874, d10, None),  # 10
        (8.153, 0.68, (1.84666, 23.9)),
        (7.26, 1.79, None),
        (0.0, d13, None),  # 13: stop
        (6.907, 4.82, (1.76802, 49.2)),
        (-14.216, d15, None),  # 15
        (-48.237, 0.67, (1.82115, 24.1)),
        (5.665, 1.42, None),
        (11.711, 1.95, (1.744, 44.8)),
        (-7.564, 0.55, (1.94595, 18)),
        (-14.906, 4.48, None),  # 20
        (0.0, 2.0, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
