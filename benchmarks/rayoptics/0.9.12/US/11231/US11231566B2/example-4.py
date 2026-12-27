"""US11231566B2/example-4: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d23, d25
    1: (24.72, 4.0, 44.8, 2.0, 24.453, 3.531, 30.484, 0.101),
    2: (46.32, 4.0, None, 18.027, 5.483, 1.737, 46.169, 0.102),
    3: (67.9, 4.0, None, 34.324, 0.1, 0.1, 56.802, 0.102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 9.70747e-06, -3.5277e-08, 6.58152e-11, -4.95165e-14),
    5: (-1.0, 2.00742e-05, 3.39646e-08, -2.35998e-10, 6.14412e-13),
    11: (0.0, -1.87683e-05, -3.17314e-08, -8.74929e-11, 1.27393e-13),
    18: (0.0, -2.29499e-05, -5.63341e-08, 5.89446e-10, -2.45654e-12),
    19: (0.0, 2.51719e-05, -1.53372e-07, 1.18933e-09, -4.11191e-12),
    23: (0.0, -2.18656e-06, 7.65289e-08, -5.83461e-10, 2.30823e-12),
}  # fmt: skip


def rows(d3, d9, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.62477, 2.15, (1.84666, 23.8)),  # 1
        (57.73166, 8.6, (1.755, 52.3)),
        (1380.4794, d3, None),
        (-252.60716, 2.0, (1.85135, 40.1)),
        (19.73259, 11.312, None),  # 5
        (-40.46779, 1.5, (1.49782, 82.6)),
        (146.36804, 0.1, None),
        (64.01884, 4.055, (2.001, 29.1)),
        (-126.68848, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (30.22445, 3.0, (1.59201, 67)),
        (51.2763, 5.037, None),
        (57.69494, 3.0, (1.85896, 22.7)),
        (-45.14666, 0.1, None),
        (106.93037, 4.3, (1.49782, 82.6)),  # 15
        (-30.19382, 1.5, (1.85896, 22.7)),
        (23.72608, 2.966, None),
        (23.40247, 6.0, (1.4971, 81.5)),
        (-18.45086, d19, None),
        (757.78393, 2.8, (1.92119, 24)),  # 20
        (-62.34786, 0.172, None),
        (-73.09604, 1.5, (1.80139, 45.5)),
        (26.98448, d23, None),
        (0.0, 1.5, (1.5168, 64.1)),
        (0.0, d25, None),  # 25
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
    # From surface 23, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
