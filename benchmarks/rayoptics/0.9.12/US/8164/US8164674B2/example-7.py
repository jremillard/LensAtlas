"""US8164674B2/example-7: zoom lens, 9 elements, 5.052 to 48.617 mm, f/3.4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.05229, 3.40153, 40.35, 0.3, 14.06974, 2.81117, 3.12073, 0.38681),
    2: (15.65132, 5.28247, None, 9.64514, 6.46875, 11.05626, 3.10223, 0.40648),
    3: (48.61681, 6.0, None, 21.08815, 1.26274, 13.86156, 1.89427, 0.41649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.9253e-06, -1.5952e-08, 1.4159e-10, -6.5161e-13, 0.0),
    4: (0.0, -2.1138e-05, 2.2478e-09, -2.9813e-08, 1.7957e-11, 5.5317e-12),
    5: (0.0, 1.7903e-04, -1.5177e-06, 1.1439e-06, -4.2482e-08, -6.0356e-12),
    8: (0.0, -3.5628e-04, 1.1734e-08, -6.7191e-07, 3.2115e-08, -3.0697e-10),
    10: (0.0, -4.8237e-04, -1.0718e-07, 9.6535e-06, -2.4331e-06, 2.5124e-07),
    11: (0.0, 1.0129e-03, 5.9423e-05, 1.854e-06, -3.2889e-07, 8.6254e-08),
    16: (0.0, -2.4381e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.3932, 4.2, (1.58913, 61.14)),  # 1
        (-35.7876, 0.1, (1.63387, 23.38)),
        (-98.3276, d3, None),
        (385.028, 0.8, (1.85135, 40.1)),
        (6.6547, 3.0343, None),  # 5
        (-83.5231, 1.7176, (1.94595, 17.98)),
        (-14.0164, 0.7, (1.7432, 49.34)),
        (68.5938, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (4.7393, 2.6443, (1.59201, 67.02)),  # 10
        (-20.9923, 0.101, None),
        (7.1479, 1.7543, (1.497, 81.54)),
        (-7.1254, 0.4187, (1.62004, 36.26)),
        (3.2804, d14, None),
        (23.5029, 3.543, (1.52542, 55.78)),  # 15
        (-10.9882, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d20, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
