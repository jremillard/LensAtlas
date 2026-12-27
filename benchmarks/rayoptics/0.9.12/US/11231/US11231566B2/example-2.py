"""US11231566B2/example-2: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d21, d25
    1: (24.72, 4.0, 43.4, 2.0, 22.008, 3.665, 11.952, 0.101),
    2: (46.31, 4.0, None, 18.199, 6.706, 3.116, 25.405, 0.102),
    3: (67.9, 4.0, None, 30.446, 1.701, 1.77, 36.955, 0.102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 4.80528e-06, -2.54101e-08, 4.94759e-11, -4.51789e-14),
    5: (-1.0, 2.73459e-05, 3.32316e-08, 9.23524e-12, -2.12635e-13),
    11: (0.0, -5.44666e-06, -6.91574e-09, -1.69497e-11, 3.80992e-13),
    18: (0.0, -2.14682e-05, 1.69238e-07, -7.34656e-11, -4.73585e-12),
    19: (0.0, 2.20572e-05, 1.07214e-07, 3.49803e-10, -7.90497e-12),
    20: (0.0, 4.65831e-07, 4.17596e-08, -6.5721e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.37239, 2.191, (1.84666, 23.8)),  # 1
        (51.98777, 8.571, (1.755, 52.3)),
        (2070.6765, d3, None),
        (641.99827, 2.0, (1.85135, 40.1)),
        (16.81311, 8.912, None),  # 5
        (-42.25332, 1.5, (1.49782, 82.6)),
        (110.99976, 0.132, None),
        (41.80583, 3.451, (2.00069, 25.5)),
        (1058.3395, d9, None),
        (0.0, 1.5, None),  # 10: stop
        (39.00831, 2.77, (1.4971, 81.5)),
        (140.27569, 0.1, None),
        (43.60704, 3.0, (1.85896, 22.7)),
        (289.56516, 0.1, None),
        (18.654, 3.904, (1.49782, 82.6)),  # 15
        (75.27582, 1.5, (1.85896, 22.7)),
        (16.9154, 7.449, None),
        (23.17679, 5.123, (1.4971, 81.5)),
        (-24.33043, d19, None),
        (99.02941, 1.5, (1.7433, 49.3)),  # 20
        (22.73753, d21, None),
        (-272.2891, 4.264, (1.48749, 70.3)),
        (-65.54087, 16.319, None),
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
