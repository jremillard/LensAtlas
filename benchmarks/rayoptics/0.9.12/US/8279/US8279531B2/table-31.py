"""US8279531B2/table-31: zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (5.06, 3.41984, 41.2302, 16.6602, 3.8, 2.6, 0.370616),
    2: (10.9699, 5.38986, None, 8.015, 5.2311, 9.814, 0.339383),
    3: (22.0618, 6.09991, None, 0.9, 11.3415, 10.8187, 0.399041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -7.82078e-05, -2.22356e-06, 4.77213e-08, -9.42847e-10),
    9: (-0.370659, 1.88011e-04, 1.95044e-06, 7.98942e-08, 3.71832e-09),
    14: (0.0, -1.38155e-03, -6.73421e-06, -6.05089e-07, 0.0),
    16: (0.0, 1.46224e-04, 2.48664e-06, 1.18843e-08, 0.0),
    18: (0.0, 2.48033e-04, 1.83654e-07, -4.07955e-07, 0.0),
    19: (0.0, 7.39038e-04, -2.40974e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.6826, 0.7, (1.99, 30)),  # 1
        (9.882, 2.32, None),
        (0.0, 8.76, (1.84666, 23.8)),
        (0.0, 2.0715, None),
        (-7.3324, 0.4, (1.72916, 54.7)),  # 5
        (36.7937, 1.4705, (1.84666, 23.8)),
        (-16.3904, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (7.2431, 2.3525, (1.51443, 63.3)),
        (27.3476, 0.9973, None),  # 10
        (7.5781, 2.8997, (1.497, 81.6)),
        (-9.5294, 0.4, (1.8061, 33.3)),
        (19.4765, 0.3, None),
        (16.2468, 1.6654, (1.51443, 63.3)),
        (-13.2292, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (7.0823, d17, None),
        (15.6443, 2.7029, (1.60602, 57.4)),
        (-15.9662, 3.0, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
