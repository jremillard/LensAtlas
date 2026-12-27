"""US8014079B2/table-8: zoom lens, 9 elements, 4.653 to 34.893 mm, f/3.39 to 6.13. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6532, 3.39062, 41.3389, 0.33, 11.025, 3.2861, 4.4198, 0.847507),
    2: (12.7463, 4.90571, None, 6.2145, 4.795, 9.9694, 4.5396, 0.821105),
    3: (34.8928, 6.12988, None, 13.0, 0.89, 15.6596, 3.4926, 0.851895),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 7.11781e-06, 1.29957e-06, -6.71076e-08, 1.83321e-09, -2.64889e-11, 1.58897e-13),
    5: (0.0, -5.41893e-04, -2.74186e-05, 6.68199e-06, -1.14304e-06, 7.39873e-08, -2.04786e-09),
    11: (0.0, -7.23575e-04, 1.26368e-04, -3.8613e-05, 7.68227e-06, 1.54012e-07, -9.57976e-08),
    12: (0.0, 1.78219e-03, 2.08679e-04, -6.97604e-05, 1.8795e-05, -1.02863e-06, -5.57732e-08),
    16: (0.0, 1.30949e-03, -1.04056e-04, 5.71297e-06, -1.30572e-07, 0.0, 0.0),
    17: (0.0, 1.62164e-03, -1.33226e-04, 6.62129e-06, -1.45371e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.5745, 0.5, (1.84666, 23.8)),  # 1
        (11.617, 3.12, (1.58332, 59.1)),
        (-123.691, d3, None),
        (-130.315, 0.3, (1.8047, 41)),
        (4.467, 2.52, None),  # 5
        (-15.053, 0.3, (1.816, 46.6)),
        (80.658, 0.17, None),
        (13.14, 0.98, (1.94595, 18)),
        (0.0, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.452, 2.41, (1.51845, 70)),
        (-12.787, 0.15, None),
        (5.787, 0.94, (1.65128, 38.3)),
        (14.226, 0.4, (1.84666, 23.8)),
        (3.655, d15, None),  # 15
        (15.8812, 1.4808, (1.58332, 59.1)),
        (-41.564, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d19, None),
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
