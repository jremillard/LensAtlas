"""US8270090B2/example-4: zoom lens, 12 elements, 5.08 to 17.8 mm, f/3.51 to 4.85. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.08, 3.51, 40.16, 0.5, 11.39, 5.42, 1.51),
    2: (9.4, 4.4, None, 6.81, 5.08, 3.87, 3.06),
    3: (17.8, 4.85, None, 11.39, 0.5, 2.05, 4.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.92898e-06, -1.51793e-06, -1.45428e-08, 1.07679e-09),
    7: (0.0, 4.70669e-05, -1.85915e-06, 1.3445e-08, 6.20817e-10),
    13: (0.0, -1.08744e-04, -1.2544e-05, 4.35562e-06, -1.76051e-07),
    14: (0.0, 2.15233e-04, -2.32177e-05, 7.37206e-06, -3.48784e-07),
    16: (0.0, -3.51981e-04, -3.85528e-05, 5.38642e-06, -3.09463e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.959, 0.8, (2.00069, 25.46)),  # 1
        (10.026, 2.01, None),
        (0.0, 8.2, (2.00069, 25.46)),
        (0.0, 0.3, None),
        (15.9, 2.87, (1.76802, 49.24)),  # 5
        (-19.059, 0.5, (1.92286, 20.88)),
        (-19.884, d7, None),
        (43.853, 0.5, (1.883, 40.76)),
        (7.265, 1.25, None),
        (-17.823, 0.45, (1.883, 40.76)),  # 10
        (8.797, 1.04, (1.92286, 20.88)),
        (3459.522, d12, None),
        (7.423, 1.54, (1.61881, 63.85)),
        (-1923.137, 1.0, None),
        (0.0, d15, None),  # 15: stop
        (7.762, 2.21, (1.62299, 58.12)),
        (-8.733, 0.54, (1.92286, 20.88)),
        (-16.05, d18, None),
        (-16.149, 0.5, (2.0033, 28.27)),
        (4.429, 3.06, (1.497, 81.54)),  # 20
        (47.507, 1.08, None),
        (15.496, 1.84, (1.84666, 23.78)),
        (-90.773, 2.97, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
