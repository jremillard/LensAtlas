"""US11106023B2/example-6: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d25
    1: (24.72, 4.0, 44.7, 2.0, 21.834, 4.82, 6.816, 13.027),
    2: (46.31, 4.09, None, 17.776, 7.167, 7.522, 4.114, 23.878),
    3: (67.9, 4.0, None, 29.427, 2.262, 10.636, 1.0, 31.619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.28397e-05, 5.52091e-08, -3.85159e-11, 3.96575e-13),
    11: (0.0, -1.0242e-05, -5.12185e-09, -2.80701e-11, -2.18997e-13),
    19: (0.0, -3.49441e-05, -2.07361e-07, 1.87328e-09, -1.7079e-11),
    22: (0.0, 7.106e-06, -6.76172e-08, 4.93526e-10, -2.53168e-12),
}  # fmt: skip


def rows(d3, d9, d18, d22, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.32635, 2.039, (1.80809, 22.7)),  # 1
        (41.9792, 8.268, (1.755, 52.3)),
        (207.34902, d3, None),
        (1000.0, 2.0, (1.82886, 42.3)),
        (15.73567, 8.461, None),  # 5
        (-59.96573, 1.5, (1.49782, 82.6)),
        (49.78382, 0.15, None),
        (35.18437, 4.075, (1.98917, 26.2)),
        (1619.5804, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (25.5, 4.17, (1.55332, 71.7)),
        (-65.45591, 3.367, None),
        (-32.91804, 3.671, (1.83645, 42.6)),
        (-14.77178, 1.5, (1.94754, 27.1)),
        (-26.35178, 0.15, None),  # 15
        (26.26299, 1.5, (1.99662, 26.6)),
        (13.56251, 3.695, (1.64836, 33.2)),
        (37.92217, d18, None),
        (-45.13942, 1.5, (1.58313, 59.4)),
        (-55.10622, 4.314, None),  # 20
        (-45.22291, 5.0, (1.55332, 71.7)),
        (-17.65257, d22, None),
        (-60.30075, 8.069, (1.65648, 32.5)),
        (-15.5, 1.5, (1.75698, 36.7)),
        (290.03399, d25, None),  # 25
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, 0.1, None),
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
    # From surface 25, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
