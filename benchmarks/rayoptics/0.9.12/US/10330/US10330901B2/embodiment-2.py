"""US10330901B2/embodiment-2: zoom lens, 12 elements, 5.92 to 43.77 mm, f/1.64 to 5.35. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (5.92, 1.64, 59.6, 47.98, 2.7, 1.93, 9.88),
    2: (13.9, 2.95, 22.2, 30.32, 12.61, 15.31, 4.25),
    3: (43.77, 5.35, 6.93, 3.84, 39.26, 15.78, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.836737, 1.15443e-05, 4.49518e-08, -5.69e-11, 1.2229e-12),
    9: (0.0, 4.15633e-05, -6.09594e-08, -5.77203e-12, 0.0),
    15: (0.0, -1.51065e-04, 1.86197e-06, -3.61048e-08, 0.0),
    16: (0.148515, -1.11873e-04, 1.81963e-06, -2.50833e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.053, 1.2, (1.7725, 49.6)),  # 1
        (16.31, 11.43, None),
        (-46.834, 1.0, (1.59522, 67.7)),
        (133.274, 0.12, None),
        (32.043, 1.89, (1.99692, 16.4)),  # 5
        (48.251, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (15.785, 3.45, (1.8061, 40.7)),
        (-84.917, 0.36, None),
        (18.372, 1.83, (1.497, 81.5)),  # 10
        (88.817, 0.5, (1.85478, 24.8)),
        (12.308, 2.72, None),
        (-41.652, 1.65, (1.43875, 94.9)),
        (-16.447, d14, None),
        (-28.81, 0.5, (1.58313, 59.4)),  # 15
        (24.957, 2.32, None),
        (-8.515, 2.01, (1.883, 40.8)),
        (-9.0, d18, None),
        (21.2, 3.52, (1.59522, 67.7)),
        (-119.656, 0.42, None),  # 20
        (20.121, 3.38, (1.7725, 49.6)),
        (-97.773, 0.55, (1.95906, 17.5)),
        (66.677, d23, None),
        (0.0, 1.75, (1.51633, 64.1)),
        (0.0, 0.4, None),  # 25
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
