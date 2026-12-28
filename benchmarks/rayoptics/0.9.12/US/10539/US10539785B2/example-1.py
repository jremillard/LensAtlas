"""US10539785B2/example-1: zoom lens, 7 elements, 5.36 to 25.24 mm, f/1.85 to 5.87. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d13, d15
    1: (5.36, 1.85, 35.78, 18.3, 1.0, 3.71, 3.06),
    2: (15.23, 4.26, 16.98, 1.94, 2.63, 15.93, 2.9),
    3: (25.24, 5.87, 10.44, 1.51, -0.1, 28.15, 2.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.02625e-04, 7.8701e-06, -1.26746e-07, 7.76461e-10),
    2: (0.0, -4.77965e-04, 1.90614e-06, 5.66789e-08, -4.59701e-09),
    6: (0.0, -2.98216e-04, -4.10038e-06, -5.92404e-08, 0.0),
    7: (0.0, -4.58162e-04, 7.11715e-06, -3.73866e-09, 0.0),
    11: (0.0, -5.15595e-04, 4.42038e-06, 1.67647e-06, 0.0),
}  # fmt: skip


def rows(d4, d5, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-126.177, 0.85, (1.85104, 40.3)),  # 1
        (7.048, 2.93, None),
        (13.616, 1.6, (1.95906, 17.5)),
        (26.806, d4, None),
        (0.0, d5, None),  # 5: stop
        (6.79, 2.67, (1.76753, 49.3)),
        (18.546, 0.21, None),
        (6.754, 1.65, (1.48749, 70.2)),
        (13.961, 0.51, (1.85478, 24.8)),
        (4.278, 0.91, None),  # 10
        (6.751, 1.77, (1.6935, 53.2)),
        (33.956, 1.46, None),
        (0.0, d13, None),
        (22.424, 1.93, (1.48749, 70.2)),
        (-38.354, d15, None),  # 15
        (0.0, 1.3, (1.51633, 64.1)),
        (0.0, 0.87, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
