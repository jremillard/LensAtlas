"""US8390938B2/example-2: zoom lens, 7 elements, 4.53 to 21.74 mm, f/3.5 to 6. RayOptics 0.9.12.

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
    1: (4.53, 3.5, 49.03, 16.55, 2.0, 3.11),
    2: (9.8, 5.11, None, 6.1, 7.26, 3.42),
    3: (21.74, 6.0, None, 1.5, 20.18, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.6888e-04, -8.84965e-06, 6.14251e-08, 0.0),
    2: (-3.135, 1.34192e-03, 1.05982e-06, -5.74933e-07, 8.39406e-09),
    3: (0.0, -1.1954e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.19553e-04, -1.03634e-06, -2.38329e-08, 0.0),
    6: (-0.438, -3.79081e-04, 3.77178e-05, -6.63306e-06, 7.546e-07),
    7: (0.0, 5.13385e-04, 2.51731e-05, -5.09002e-06, 8.5342e-07),
    14: (0.0, 1.92331e-04, -4.48192e-06, 4.05357e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-29.34, 0.7, (1.85135, 40.1)),  # 1
        (6.777, 1.52, None),
        (10.86, 2.0, (2.0017, 20.6)),
        (30.132, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.337, 2.0, (1.69839, 56.54)),
        (-16.575, 0.1, None),
        (12.761, 1.75, (1.83481, 42.71)),
        (-9.077, 0.6, (1.90366, 31.32)),
        (3.726, 0.6, None),  # 10
        (6.026, 1.1, (1.497, 81.54)),
        (10.694, d12, None),
        (604.034, 1.6, (1.85135, 40.1)),
        (-15.867, d14, None),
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
