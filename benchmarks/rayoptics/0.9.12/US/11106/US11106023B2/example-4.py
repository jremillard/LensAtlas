"""US11106023B2/example-4: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d26, d28
    1: (24.72, 4.0, 43.6, 1.8, 23.692, 5.643, 8.025, 12.46, 0.1),
    2: (46.31, 4.18, None, 17.426, 7.926, 9.324, 4.345, 24.834, 0.101),
    3: (67.9, 4.0, None, 32.352, 2.285, 11.669, 2.0, 32.078, 0.101),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.93492e-05, 2.97056e-08, 3.40451e-11, 1.36704e-13),
    11: (0.0, -5.53738e-06, 5.67727e-10, 5.02317e-11, -4.30689e-13),
    22: (0.0, 1.49131e-05, -1.16787e-08, 1.79818e-12, -2.00447e-13),
    24: (0.0, 3.34976e-06, 2.85281e-08, -3.37056e-11, 3.81301e-13),
}  # fmt: skip


def rows(d3, d9, d18, d22, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.69882, 2.15, (1.84666, 23.8)),  # 1
        (49.37863, 8.183, (1.755, 52.3)),
        (439.48582, d3, None),
        (1000.0, 2.0, (1.7425, 49.4)),
        (17.13499, 9.947, None),  # 5
        (-92.86562, 1.5, (1.755, 52.3)),
        (89.43926, 1.284, None),
        (45.22218, 3.631, (2.00069, 25.5)),
        (1279.9305, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (25.91677, 3.597, (1.55332, 71.7)),
        (261.64746, 0.3, None),
        (38.95443, 1.0, (1.83481, 42.7)),
        (23.18065, 4.122, (1.618, 63.3)),
        (-155.71305, 4.035, None),  # 15
        (-65.68195, 1.0, (1.83481, 42.7)),
        (15.75952, 5.135, (1.618, 63.3)),
        (-32.57355, d18, None),
        (-20.56363, 2.0, (1.801, 34.9)),
        (-34.41474, 1.0, None),  # 20
        (89.46436, 6.0, (1.59201, 67)),
        (-24.96683, d22, None),
        (-34.33374, 3.425, (1.55332, 71.7)),
        (-23.28316, 4.52, None),
        (-24.47581, 1.5, (1.61881, 63.9)),  # 25
        (132.00709, d26, None),
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, d28, None),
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
