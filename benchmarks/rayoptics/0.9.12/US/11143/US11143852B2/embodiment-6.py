"""US11143852B2/embodiment-6: zoom lens, 16 elements, 24.7 to 68 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d24, d30
    1: (24.7, 2.9028, 42.2046, 1.0, 30.441, 3.6953, 6.9276, 10.5001),
    2: (49.9999, 2.9012, None, 17.523, 6.1788, 1.8047, 8.8182, 25.4989),
    3: (68.0, 2.8996, None, 33.0236, 1.3, 1.0, 9.623, 29.2137),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.24988e-06, -1.66142e-09, -2.63883e-12, 4.74801e-15, -2.52742e-18),
    11: (0.0, 8.09226e-06, -2.11044e-08, 1.56833e-10, -3.14472e-13, 0.0),
    12: (0.0, -3.66948e-08, -3.27265e-08, 1.51394e-10, -3.94734e-13, 0.0),
    14: (0.0, -8.83574e-06, -3.75055e-09, -6.865e-11, -7.24861e-14, 3.21734e-16),
    15: (0.0, -9.08618e-07, 7.26658e-09, -6.35024e-11, -1.07811e-13, 7.11002e-16),
    19: (0.0, -8.06138e-06, -1.62754e-08, 6.41258e-11, -1.1879e-13, 7.65648e-17),
    20: (0.0, 2.73643e-06, -1.38139e-08, 2.15996e-11, 8.2856e-14, 0.0),
    23: (0.0, -1.90993e-06, -1.00835e-10, -7.87563e-12, -9.9655e-14, 1.21343e-15),
    24: (0.0, -3.62666e-06, -1.03642e-08, 1.32309e-10, -9.0693e-13, 3.6518e-15),
}  # fmt: skip


def rows(d5, d12, d22, d24, d30):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (313.5371, 1.5, (1.84666, 23.78)),  # 1
        (99.2888, 6.4887, (1.883, 40.8)),
        (697.1234, 0.2, None),
        (67.8579, 6.6276, (1.618, 63.39)),
        (211.3308, d5, None),  # 5
        (185.5343, 1.4, (1.80139, 45.45)),
        (18.2671, 9.6435, None),
        (-99.2772, 1.3, (1.6993, 51.11)),
        (26.2105, 10.0, (1.7495, 35.28)),
        (-39.0628, 1.321, None),  # 10
        (-27.8901, 1.5, (1.59201, 67.02)),
        (-50.9104, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (85.7451, 2.3031, (1.61881, 63.85)),
        (-776.7378, 9.8288, None),  # 15
        (54.21, 7.679, (1.59282, 68.62)),
        (-25.5578, 1.2, (1.85026, 32.27)),
        (-33.1229, 0.2, None),
        (547.9488, 1.5, (1.73077, 40.51)),
        (28.7932, 0.2, None),  # 20
        (26.0335, 7.8707, (1.59282, 68.62)),
        (-56.7976, d22, None),
        (129.0533, 1.0, (1.861, 37.1)),
        (24.5284, d24, None),
        (43.1237, 9.4497, (1.56732, 42.82)),  # 25
        (-35.6052, 1.4436, None),
        (783.3285, 0.8, (1.59282, 68.62)),
        (45.7837, 7.3325, None),
        (-22.709, 0.8, (1.8919, 37.13)),
        (-36.7314, d30, None),  # 30
        (0.0, 2.5, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
