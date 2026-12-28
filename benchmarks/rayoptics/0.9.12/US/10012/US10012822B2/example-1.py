"""US10012822B2/example-1: zoom lens, 12 elements, 12.227 to 50.969 mm, f/3.62 to 5.96. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, object distance, d3, d9, d17, d19, d23
    1: (12.2271, 3.62315, 41.6844, 159.4235, 0.5, 25.4195, 3.4558, 5.6361, 14.087246),
    2: (25.2823, 4.61723, 21.7706, 157.3566, 10.6762, 7.77, 7.0157, 11.6165, 14.087761),
    3: (50.9694, 5.96246, 10.4088, 124.7962, 35.7766, 3.0194, 8.504, 22.3388, 14.088597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -2.79478e-05, -7.73874e-07, 3.47864e-08, -8.32552e-10, 7.96233e-12),
    13: (0.0, -3.73188e-05, 2.62144e-06, -1.76305e-07, 4.59616e-09, -8.03868e-11),
    14: (0.0, 2.20394e-05, 7.52495e-07, -7.07784e-08, 9.81716e-10, -3.392e-11),
    20: (0.0, -4.40472e-05, 7.16309e-07, -5.51273e-09, 0.0, 0.0),
    21: (0.0, -4.42085e-05, 5.26469e-07, -3.83691e-09, -3.92159e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.9716, 1.25, (1.8061, 33.3)),  # 1
        (26.9574, 8.3922, (1.5168, 64.2)),
        (290.2979, d3, None),
        (66.334, 1.1, (1.90366, 31.3)),
        (11.9766, 5.1398, None),  # 5
        (-74.9292, 0.8, (1.72916, 54.7)),
        (23.7598, 2.2188, None),
        (23.107, 2.2104, (1.94595, 18)),
        (86.8852, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (24.2091, 1.5639, (1.58699, 59.5)),
        (-108.2962, 5.968, None),
        (22.0463, 2.0594, (1.5338, 55.6)),
        (-47.0437, 1.0, None),
        (1783.1386, 0.6, (1.8061, 33.3)),  # 15
        (9.6377, 3.5605, (1.59282, 68.6)),
        (-18.963, d17, None),
        (-184.7927, 0.6, (1.59282, 68.6)),
        (14.4229, d19, None),
        (-29.3718, 1.5, (1.5338, 55.6)),  # 20
        (-26.2789, 0.25, None),
        (274.9844, 2.2653, (1.5811, 61.8)),
        (-59.2763, d23, None),
    ]


def build(table, epd, angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(build(table, focal / f_number, 0.0)).bfl
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
