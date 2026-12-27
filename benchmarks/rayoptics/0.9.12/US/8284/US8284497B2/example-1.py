"""US8284497B2/example-1: zoom lens, 9 elements, 5.12 to 34.13 mm, f/3.81 to 5.85. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18, d22
    1: (5.12, 3.81, 39.75, 0.4963, 10.6111, 1.8929, 3.4417, 0.418308),
    2: (13.22, 5.36, None, 6.6542, 5.138, 6.9171, 3.8337, 0.38265),
    3: (34.13, 5.85, None, 14.5132, 1.4175, 8.8717, 3.2657, 0.396064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.8357e-06, -4.8326e-09, 0.0, 0.0),
    6: (0.0, -2.9073e-03, 2.7758e-04, -1.0875e-05, 1.68e-07),
    7: (0.3365, -3.2517e-03, 3.3121e-04, -1.3966e-05, 2.3361e-07),
    11: (0.6252, -2.533e-03, -1.016e-04, 0.0, 0.0),
    12: (2.8965, 1.0779e-03, 1.3097e-06, 0.0, 0.0),
    17: (0.0, 3.0469e-04, 1.1162e-05, -6.966e-07, 1.7683e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.0505, 0.8, (1.94595, 17.98)),  # 1
        (13.9501, 3.9, (1.85135, 40.1)),
        (147.9135, d3, None),
        (40.3153, 0.8, (1.883, 40.77)),
        (5.741, 2.4, None),  # 5
        (-700.0, 0.7, (1.85135, 40.04)),
        (7.2742, 0.55, None),
        (8.7056, 1.4, (1.94595, 17.98)),
        (36.0222, d9, None),
        (0.0, -0.25, None),  # 10: stop
        (4.9392, 2.0, (1.49561, 82.19)),
        (-7.7613, 0.45, None),
        (5.6401, 1.4, (1.7725, 49.61)),
        (-1991.1, 0.45, (1.90366, 31.27)),
        (3.2485, 0.6, None),  # 15
        (0.0, d16, None),
        (19.7012, 2.5, (1.53113, 55.73)),
        (-17.6818, d18, None),
        (0.0, 0.21, (1.5168, 64.12)),
        (0.0, 0.39, None),  # 20
        (0.0, 0.5, (1.5168, 64.12)),
        (0.0, d22, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
