"""US8780451B2/embodiment-2: zoom lens, 8 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14, d16
    1: (14.4901, 3.64081, 41.1705, 17.1452, 3.1505, 6.1365, 14.198715),
    2: (24.234, 5.30486, None, 6.6315, 8.9183, 6.1547, 14.198586),
    3: (40.5302, 5.82421, None, 0.6, 17.7188, 7.8054, 14.198091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.2066e-05, -1.76669e-07, 0.0, 0.0),
    2: (0.0, 2.37301e-05, 4.41999e-07, 0.0, 0.0),
    5: (0.0, -1.43956e-04, 1.78509e-06, 0.0, 0.0),
    6: (0.0, -7.82448e-05, 1.98131e-06, 0.0, 0.0),
    7: (0.0, -2.77853e-05, 3.01868e-07, 0.0, 0.0),
    8: (0.0, 9.37123e-05, -1.02967e-07, 8.87091e-09, -6.7456e-11),
    13: (0.0, -1.64682e-04, 6.28293e-07, 0.0, 0.0),
    14: (0.0, -1.42056e-04, -1.38794e-07, 0.0, 0.0),
    15: (0.0, 1.88815e-05, -5.91514e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.2641, 0.9, (1.81, 41)),  # 1
        (10.3893, 5.2825, None),
        (-26.1393, 0.6, (1.618, 63.4)),
        (55.8234, 0.2, None),
        (12.4589, 1.3657, (2.0196, 21.5)),  # 5
        (17.9307, d6, None),
        (11.9124, 3.0809, (1.772, 50)),
        (-72.9773, 1.5, None),
        (0.0, 1.5, None),  # 9: stop
        (578.367, 0.3, (1.8061, 33.3)),  # 10
        (7.325, 2.6438, (1.497, 81.6)),
        (-14.7664, d12, None),
        (-93.8491, 0.5, (1.54, 56)),
        (13.1294, d14, None),
        (40.6889, 3.0648, (1.854, 40.4)),  # 15
        (-64.4897, d16, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
