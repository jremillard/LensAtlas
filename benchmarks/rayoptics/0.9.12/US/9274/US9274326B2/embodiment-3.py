"""US9274326B2/embodiment-3: zoom lens, 9 elements, 3.35 to 18.554 mm, f/2.47 to 7.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d19
    1: (3.3499, 2.47058, 65.6913, 11.9088, 2.354, 1.6, 0.497568),
    2: (7.8785, 3.77635, 27.6256, 3.8006, 3.568, 4.5766, 0.524349),
    3: (18.5539, 7.02377, 11.9865, 0.5, 4.5, 13.3628, 0.441031),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.20238e-03, 2.17658e-04, -6.31363e-06, 6.74808e-08, 0.0, 0.0, 0.0),
    4: (0.0, -2.86474e-03, 2.03332e-04, -3.9735e-06, 4.16378e-09, 0.0, 0.0, 0.0),
    5: (0.0, -3.16879e-04, 6.75792e-05, -6.36942e-06, 4.58581e-07, -3.11896e-08, 1.16039e-09, -1.5698e-11),
    6: (0.0, -6.39966e-04, 1.0304e-04, -7.80486e-06, 1.78116e-07, -1.32873e-10, 0.0, 0.0),
    11: (0.0, -6.83493e-03, -1.67841e-03, -3.0473e-04, -2.98412e-06, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -3.62109e-03, -1.97182e-03, -7.75409e-04, 5.84871e-05, 0.0, 0.0, 0.0),
    13: (0.0, -1.48948e-02, 1.54731e-03, -1.52913e-04, 1.01043e-05, 0.0, 0.0, 0.0),
    14: (0.0, -1.7986e-02, 1.79049e-03, -1.8602e-04, 1.01395e-05, 0.0, 0.0, 0.0),
    15: (0.0, -3.52868e-04, 4.73256e-05, -1.50508e-06, 1.418e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.9299, 0.3, (1.883, 40.8)),  # 1
        (6.1609, 3.6652, None),
        (33.5242, 0.3, (1.8047, 41)),
        (6.9991, 0.6341, None),
        (7.8772, 1.2943, (2.102, 16.8)),  # 5
        (12.4792, d6, None),
        (0.0, -0.2, None),  # 7: stop
        (3.5674, 2.9059, (1.5168, 64.2)),
        (-6.0816, 0.4, (2.00272, 19.3)),
        (-12.1583, 0.15, None),  # 10
        (2.853, 0.7542, (1.52996, 55.8)),
        (2.3435, d12, None),
        (5.2435, 0.6, (1.52996, 55.8)),
        (3.8394, d14, None),
        (25.9654, 1.4274, (1.75501, 51.2)),  # 15
        (-24.1476, 0.5, (1.497, 81.6)),
        (-50.0, 0.31, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
