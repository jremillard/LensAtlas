"""US7974012B2/example-3: zoom lens, 17 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d24, d31
    1: (18.4, 3.7, 38.6, 1.79, 20.718, 2.032, 9.402, 38.399728),
    2: (54.0, 5.1, 14.0, 23.037, 7.77, 6.185, 5.249, 56.889225),
    3: (102.5, 5.9, 7.6, 34.787, 3.0, 7.782, 3.652, 67.198089),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (23.2949, 2.55426e-06, -2.76351e-08, 2.3773e-11, -3.74852e-14),
    21: (-5.6845, -3.66407e-06, 2.99667e-08, 0.0, 0.0),
    28: (-0.0801, 1.1882e-05, 1.03377e-08, 1.69107e-11, -4.18115e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (168.5241, 1.8, (1.84666, 23.78)),  # 1
        (63.9191, 7.2344, (1.60311, 60.67)),
        (-300.0632, 0.1, None),
        (46.7411, 4.4, (1.6968, 55.52)),
        (136.3067, d5, None),  # 5
        (103.2719, 0.2, (1.55389, 38.09)),
        (90.0, 1.25, (1.83481, 42.72)),
        (11.9191, 5.6078, None),
        (-56.6965, 1.0, (1.83481, 42.72)),
        (30.5436, 0.3053, None),  # 10
        (21.3769, 5.4731, (1.84666, 23.78)),
        (-30.9544, 0.3, None),
        (-25.6945, 1.0, (1.83481, 42.72)),
        (127.3435, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (26.9094, 1.0, (1.80518, 25.43)),
        (14.3402, 4.1, (1.5168, 64.11)),
        (-54.4001, 0.2, None),
        (28.1865, 2.777, (1.49782, 82.56)),
        (-48.6011, d20, None),  # 20
        (-42.8743, 1.0, (1.8061, 40.94)),
        (15.6173, 2.4, (1.84666, 23.78)),
        (61.0904, 3.0, None),
        (0.0, d24, None),
        (-18.2298, 1.0, (1.48749, 70.4)),  # 25
        (-33.1351, 0.1, None),
        (53.1321, 5.8599, (1.58913, 61.18)),
        (-19.876, 0.5, None),
        (49.8623, 7.25, (1.48749, 70.44)),
        (-15.8905, 1.4, (1.801, 34.96)),  # 30
        (-831.522, d31, None),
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
