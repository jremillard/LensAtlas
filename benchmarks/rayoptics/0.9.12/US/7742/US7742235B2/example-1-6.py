"""US7742235B2/example-1-6: zoom lens, 6 elements, 4.747 to 16.532 mm, f/2.89 to 5.71. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.7475, 2.8868, 38.1898, 14.5443, 2.7844, 4.3767),
    2: (8.7879, 3.81013, None, 5.789, 7.9014, 4.051),
    3: (16.5318, 5.71191, None, 1.356, 17.5048, 2.4969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.52569, 9.91831e-04, -3.80305e-05, 1.55672e-06, -1.00099e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 1.02754e-04, -2.39064e-05, 1.06717e-06, -1.34725e-08, -3.79007e-10, 8.99162e-12),
    6: (-0.216738, -3.6508e-04, 3.15745e-05, -9.36779e-06, 1.02727e-06, 0.0, 0.0),
    11: (0.0, 8.92736e-05, 1.25593e-05, -5.70164e-07, 0.0, 0.0, 0.0),
    12: (0.0, 4.23038e-04, -3.06887e-05, 4.747e-06, -3.25614e-07, 7.45183e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.69591, 1.0, (1.9, 34.5)),  # 1
        (5.31144, 1.6766, None),
        (8.20655, 1.6, (2.14001, 17)),
        (12.92607, d4, None),
        (0.0, 0.35, None),  # 5: stop
        (4.63241, 2.5, (1.80359, 40.8)),
        (-16.75005, 0.4, (1.80518, 25.5)),
        (4.08986, 0.4769, None),
        (16.2649, 1.1441, (1.7725, 49.6)),
        (-16.2649, d10, None),  # 10
        (34.991, 1.52, (1.66547, 55.2)),
        (-19.75175, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, 0.8874, None),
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
