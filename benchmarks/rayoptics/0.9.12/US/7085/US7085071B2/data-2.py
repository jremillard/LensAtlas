"""US7085071B2/data-2: zoom lens, 9 elements, 5.001 to 14.6 mm, f/2.83 to 3.99. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d15, d18
    1: (5.00105, 2.8257, 32.6, 0.99857, 7.15056, 5.89443, 0.09997, 1.09996, 3.44559),
    2: (8.70106, 3.6392, 19.4, 3.65006, 4.49602, 2.01648, 3.14699, 2.13853, 3.23816),
    3: (14.59966, 3.9902, 11.6, 6.94968, 1.19946, 0.9996, 4.80819, 3.23284, 1.49935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.6062e-04, -2.8033e-06, 1.5008e-08),
    3: (0.0, -3.7455e-04, -7.5607e-07, -3.3775e-08),
    5: (0.0, 6.1124e-04, 8.96e-06, -1.0452e-06),
    6: (0.0, -1.6183e-03, 4.0365e-05, -9.1482e-06),
    10: (0.0, -4.5256e-04, -1.2357e-05, -9.2827e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d15, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-13.7597, 11.4997, (1.68893, 31.07)),  # 1
        (0.0, 0.15, None),
        (8.2086, 3.3, (1.618, 63.33)),
        (-49.7588, d4, None),
        (-11.368, 0.9, (1.7432, 49.34)),  # 5
        (4.3173, 1.5983, None),
        (10.2292, 1.3, (1.71736, 29.52)),
        (-32.6994, d8, None),
        (0.0, d9, None),  # 9: stop
        (4.7862, 3.1647, (1.7432, 49.34)),  # 10
        (20.0, 0.7, (1.84666, 23.78)),
        (4.1429, 1.0, None),
        (56.6663, 1.4, (1.6935, 53.21)),
        (-12.7945, d14, None),
        (0.0, d15, None),  # 15
        (7.8917, 3.0, (1.60311, 60.64)),
        (-20.0, 0.7, (1.84666, 23.78)),
        (304.7498, d18, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),  # 20
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
