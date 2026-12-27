"""US8873169B2/embodiment-1: zoom lens, 10 elements, 5.13 to 49 mm, f/3.36 to 6.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d16, d19
    1: (5.13, 3.36, 37.53, 1.22, 14.18, 1.0, 1.0, 5.77),
    2: (17.23, 4.65, None, 11.95, 3.23, 2.55, 3.84, 9.11),
    3: (49.0, 6.08, None, 22.28, 0.74, 3.31, 14.85, 3.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-5252.01, -5.32692e-06, 1.3816e-07, -1.21432e-09, 4.58382e-12),
    4: (-5.93737, -1.05872e-04, 1.35712e-05, -4.27092e-07, 5.42567e-09),
    5: (-0.784622, -1.58812e-04, 3.33811e-05, -1.64768e-06, 4.75099e-08),
    8: (-1.80199, 1.63638e-04, 5.62224e-05, -1.34525e-06, -4.81908e-07),
    9: (-184.161, -2.39636e-04, 7.88378e-05, -1.54282e-06, -6.56528e-07),
}  # fmt: skip


def rows(d3, d7, d14, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.65, 0.8, (1.95906, 17.5)),  # 1
        (17.488, 3.5, (1.55332, 71.7)),
        (-359.338, d3, None),
        (-25.796, 0.7, (1.85135, 40.1)),
        (5.023, 2.5, None),  # 5
        (10.101, 1.2, (1.95906, 17.5)),
        (20.039, d7, None),
        (7.048, 1.2, (1.58313, 59.4)),
        (-41.006, 0.92, None),
        (0.0, 1.48, None),  # 10: stop
        (11.557, 0.5, (1.92286, 18.9)),
        (6.44, 0.4, None),
        (56.317, 1.4, (1.60311, 60.6)),
        (-10.373, d14, None),
        (-34.865, 0.5, (1.48749, 70.2)),  # 15
        (17.99, d16, None),
        (11.617, 2.1, (1.7725, 49.6)),
        (-64.509, 0.6, (1.95906, 17.5)),
        (81.531, d19, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 20
        (0.0, 0.9, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
