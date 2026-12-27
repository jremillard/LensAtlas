"""US8988783B2/example-3: zoom lens, 13 elements, 12.25 to 39.12 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d21
    1: (12.25, 2.88, 44.555, 0.8001, 18.8282, 1.8543, 3.4178),
    2: (21.89, 2.88, None, 4.8157, 6.5905, 7.6449, 8.7826),
    3: (39.12, 2.88, None, 26.9627, 1.0728, 12.9554, 10.8036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.0694, 1.5465e-05, 9.0982e-08, -5.9141e-10, 1.5216e-12),
    5: (0.1785, -1.9529e-05, -5.1527e-08, 1.4863e-09, -1.8662e-11),
    12: (-2.8742, -2.9944e-06, -9.5769e-09, -9.2746e-10, 1.229e-13),
    13: (9.0052, 4.2067e-05, 5.929e-09, -1.0964e-09, 1.3267e-12),
    18: (-0.67, -2.138e-06, 1.6908e-08, 9.5909e-11, -9.5791e-13),
    19: (9.0261, -5.2267e-06, -6.1396e-08, 3.4378e-09, -3.4511e-11),
}  # fmt: skip


def rows(d3, d10, d18, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.8336, 2.4, (1.80518, 25.42)),  # 1
        (39.6462, 7.714, (1.618, 63.33)),
        (219.9591, d3, None),
        (122.4799, 1.5, (1.7432, 49.29)),
        (12.4496, 6.938, None),  # 5
        (-24.3734, 1.2, (1.497, 81.54)),
        (19.5116, 4.355, (1.7552, 27.51)),
        (-69.6015, 1.882, None),
        (-16.7022, 1.1, (1.7725, 49.6)),
        (-32.0865, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (29.9777, 5.816, (1.58313, 59.38)),
        (-67.2459, 3.114, None),
        (130.6893, 4.356, (1.497, 81.54)),
        (-23.9362, 0.063, None),  # 15
        (51.3215, 1.2, (1.80518, 25.42)),
        (16.5023, 7.777, (1.497, 81.54)),
        (-29.9311, d18, None),
        (190.4001, 0.92, (1.8061, 40.88)),
        (13.1575, 1.671, (2.00272, 19.32)),  # 20
        (17.0245, d21, None),
        (41.9268, 10.493, (1.48749, 70.23)),
        (-28.1005, 11.898, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),  # 25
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
