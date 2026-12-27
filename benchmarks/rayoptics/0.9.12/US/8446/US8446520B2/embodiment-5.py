"""US8446520B2/embodiment-5: zoom lens, 8 elements, 5.275 to 12.37 mm, f/2.07 to 2.9. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.2746, 2.072, 45.4615, 20.6391, 4.4541, 4.6411, 3.659, 0.893823),
    2: (8.0479, 2.42052, None, 9.1232, 4.1301, 6.4485, 4.8944, 0.886768),
    3: (12.3696, 2.90092, None, 1.5, 3.0, 8.688, 7.415, 0.872715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.833929, 6.02474e-05, 5.1432e-07, -3.69741e-09, 2.97017e-11, 0.0),
    5: (2.55396, -2.77018e-04, -8.654e-06, 1.94516e-07, -1.20753e-08, 0.0),
    9: (0.102267, -2.26353e-04, 5.3552e-06, -5.40727e-07, 1.65403e-08, 0.0),
    15: (0.0, 5.39823e-05, 8.65875e-06, -1.14875e-06, 6.05261e-08, -1.19039e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.0, 1.85, (1.68966, 53)),  # 1
        (7.057, 4.404, None),
        (13.752, 2.2, (1.92286, 20.9)),
        (19.696, d4, None),
        (10.853, 2.003, (1.8047, 41)),  # 5
        (125.0, 0.5, (1.7552, 27.5)),
        (13.135, d7, None),
        (0.0, 0.3, None),  # 8: stop
        (10.63, 2.524, (1.68863, 52.8)),
        (-51.086, 0.628, None),  # 10
        (12.32, 1.447, (1.83481, 42.7)),
        (-22.327, 0.4, (1.72825, 28.3)),
        (6.306, d13, None),
        (12.843, 2.4, (1.60602, 57.4)),
        (142.132, d15, None),  # 15
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d17, None),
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
