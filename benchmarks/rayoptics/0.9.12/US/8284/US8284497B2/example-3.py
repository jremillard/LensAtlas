"""US8284497B2/example-3: zoom lens, 9 elements, 5.13 to 34.14 mm, f/3.77 to 5.74. RayOptics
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
    1: (5.13, 3.77, 39.7, 0.57845, 9.98, 1.93061, 3.52338, 0.403664),
    2: (13.22, 5.26, None, 6.74802, 4.51736, 6.94342, 3.88512, 0.404193),
    3: (34.14, 5.74, None, 14.63847, 0.78594, 8.91209, 3.32684, 0.403059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.6583e-06, -4.0379e-09, 0.0, 0.0),
    6: (0.0, -2.9961e-03, 2.6624e-04, -9.944e-06, 1.4579e-07),
    7: (0.4816, -3.3778e-03, 3.0962e-04, -1.2459e-05, 1.9213e-07),
    11: (-1.0877, -8.8659e-04, -5.7301e-05, 0.0, 0.0),
    12: (-0.6323, 5.7087e-05, -6.8029e-05, 0.0, 0.0),
    17: (-3.0974, 3.0091e-04, 1.839e-05, -1.0409e-06, 2.2784e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.6074, 0.8, (1.94595, 17.98)),  # 1
        (14.1943, 3.9, (1.85135, 40.1)),
        (181.4111, d3, None),
        (47.9081, 0.8, (1.883, 40.77)),
        (5.8059, 2.4, None),  # 5
        (-1000.0, 0.7, (1.85135, 40.04)),
        (7.3544, 0.45, None),
        (8.7633, 1.4, (1.94595, 17.98)),
        (40.2377, d9, None),
        (0.0, 0.5, None),  # 10: stop
        (4.8464, 2.0, (1.49697, 82.42)),
        (-7.6552, 0.45, None),
        (5.7409, 1.4, (1.7725, 49.61)),
        (193.2589, 0.45, (1.90366, 31.27)),
        (3.2011, 0.6, None),  # 15
        (0.0, d16, None),
        (21.3643, 2.3, (1.53113, 56.19)),
        (-15.9966, d18, None),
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
