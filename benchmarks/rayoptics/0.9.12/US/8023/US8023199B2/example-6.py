"""US8023199B2/example-6: zoom lens, 7 elements, 4.49 to 21.56 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.49, 3.5, 45.23, 14.92, 1.23, 3.37),
    2: (9.8, 5.44, None, 6.16, 8.08, 2.55),
    3: (21.56, 6.0, None, 1.5, 20.52, 2.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.67543e-04, -3.19659e-06, 5.23731e-09, 0.0),
    2: (-3.135, 1.59061e-03, -1.99516e-05, 8.78972e-07, -1.5776e-08),
    6: (-0.009, -3.60051e-04, 2.49613e-05, -6.08935e-06, 7.546e-07),
    7: (0.0, 1.8612e-04, 2.61785e-05, -4.67752e-06, 1.01515e-06),
    11: (0.0, -1.32642e-03, -1.4523e-04, 0.0, 0.0),
    12: (0.0, 6.47255e-04, 6.74404e-06, 0.0, 0.0),
    14: (0.0, 2.0493e-04, -1.01224e-05, 1.83143e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-51.865, 0.7, (1.85135, 40.1)),  # 1
        (6.577, 1.8, None),
        (9.48, 2.0, (2.0017, 20.6)),
        (18.105, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.349, 2.0, (1.76802, 49.24)),
        (-42.129, 0.1, None),
        (10.657, 1.75, (1.7725, 49.6)),
        (-5.835, 0.6, (1.90366, 31.32)),
        (4.269, 0.6, None),  # 10
        (6.623, 1.1, (1.497, 81.54)),
        (9.614, d12, None),
        (73.671, 1.4, (1.85135, 40.1)),
        (-15.796, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.4, None),
        (0.0, 0.4, (1.517, 64.2)),
        (0.0, 0.36, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
