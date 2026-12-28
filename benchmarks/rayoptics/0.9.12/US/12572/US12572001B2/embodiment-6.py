"""US12572001B2/embodiment-6: zoom lens, 12 elements, 15.6 to 29.15 mm, f/4.54 to 5.73. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d23
    1: (15.6, 4.54, 49.09, 30.79, 2.82, 10.38, 18.33),
    2: (19.0, 4.86, 44.98, 19.62, 2.53, 8.6, 24.39),
    3: (29.15, 5.73, 35.72, 1.2, 3.93, 7.1, 34.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 8.69555e-06, -1.43147e-07, 1.23812e-09, -8.16964e-12),
    21: (0.0, 4.80363e-05, -4.52567e-08, 1.32395e-09, -7.4026e-12),
}  # fmt: skip


def rows(d8, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.382, 1.8, (2.0509, 26.9)),  # 1
        (19.375, 6.91, None),
        (148.313, 1.4, (1.95375, 32.3)),
        (28.489, 5.81, None),
        (-43.395, 1.3, (1.497, 81.5)),  # 5
        (35.729, 0.2, None),
        (35.165, 8.11, (1.79522, 32)),
        (-51.64, d8, None),
        (100.0, 1.0, (1.51753, 52.4)),
        (20.0, 2.47, (1.82588, 45)),  # 10
        (-7234.968, 3.06, None),
        (0.0, 7.94, None),  # 12: stop
        (20.503, 3.02, (1.56724, 64.1)),
        (-21.985, 0.74, None),
        (-16.908, 1.0, (1.90043, 37.4)),  # 15
        (58.603, 4.42, (1.497, 81.5)),
        (-15.011, d17, None),
        (-23.876, 1.1, (1.85, 35)),
        (-82.849, d19, None),
        (112.899, 3.87, (1.49967, 65.6)),  # 20
        (-32.833, 2.02, None),
        (-40.113, 1.5, (1.75377, 52.3)),
        (-87.118, d23, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
