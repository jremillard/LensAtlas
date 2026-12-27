"""US8446520B2/embodiment-6: zoom lens, 10 elements, 5.272 to 12.369 mm, f/2.07 to 2.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2722, 2.07113, 45.5746, 20.6299, 4.5627, 4.371, 3.9394, 0.888911),
    2: (8.0461, 2.41942, None, 9.0961, 4.1342, 6.0841, 5.2238, 0.882933),
    3: (12.3686, 2.90424, None, 1.5, 3.0, 8.1675, 7.7877, 0.868175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.3511, 5.39797e-04, -4.24274e-06, 4.317e-08, -2.06007e-10, 0.0),
    5: (2.25128, -2.69414e-04, -8.36928e-06, 1.70475e-07, -1.06907e-08, 0.0),
    10: (-0.0679889, -2.35469e-04, 7.04263e-06, -6.68534e-07, 2.0097e-08, 0.0),
    17: (0.0, 4.92082e-05, 1.12407e-05, -1.40025e-06, 7.3826e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.0, 2.289, (1.68966, 53)),  # 1
        (7.288, 4.711, None),
        (14.171, 2.2, (1.92286, 20.9)),
        (19.491, d4, None),
        (10.518, 1.927, (1.80359, 40.8)),  # 5
        (-51.34, 0.005, (1.56732, 42.8)),
        (-51.34, 0.5, (1.8061, 33.3)),
        (13.356, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.525, 2.65, (1.68863, 52.8)),  # 10
        (-54.919, 0.419, None),
        (12.872, 1.531, (1.83481, 42.7)),
        (-15.87, 0.005, (1.56732, 42.8)),
        (-15.87, 0.4, (1.72825, 28.3)),
        (6.376, d15, None),  # 15
        (12.874, 2.4, (1.60602, 57.4)),
        (97.674, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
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
