"""US10451858B2/table-4: zoom lens, 13 elements, 10.3 to 48.5 mm, f/3.65 to 5.72. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d23
    1: (10.3, 3.65, 43.22847, 2.09904, 14.54727, 4.62522, 13.516777),
    2: (35.0, 5.61, None, 21.23006, 2.9947, 4.29125, 29.967724),
    3: (48.5, 5.72, None, 29.53997, 1.8, 4.59848, 30.856359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 9.05226e-06, -3.64342e-07, 1.6434e-08, -2.40084e-10, 2.6288e-12),
    13: (0.0, -3.32881e-05, -5.73267e-07, 1.34421e-08, 0.0, 0.0),
    21: (0.0, 4.3646e-05, -1.73977e-06, -8.65204e-08, 4.98963e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (77.5097, 1.0, (1.7552, 27.57)),  # 1
        (36.9718, 5.6271, (1.58913, 61.22)),
        (167.7984, 0.1, None),
        (42.4933, 4.6381, (1.6968, 55.52)),
        (206.8356, d5, None),  # 5
        (-873.2108, 1.0, (1.7725, 49.62)),
        (7.8543, 3.6373, None),
        (-26.1695, 1.0, (1.6968, 55.52)),
        (27.7405, 0.5875, None),
        (15.7767, 2.722, (1.7552, 27.57)),  # 10
        (-33.7553, 0.6, (1.795, 45.31)),
        (131.6242, d12, None),
        (16.5456, 1.4427, (1.58887, 61.13)),
        (214.1576, d14, None),
        (0.0, 1.8, None),  # 15: stop
        (10.9743, 1.0, (1.8044, 39.61)),
        (6.8392, 2.4312, (1.49782, 82.57)),
        (-31.7167, 1.8, None),
        (12.8502, 1.7243, (1.5168, 63.88)),
        (-34.8585, 2.1512, (1.85108, 40.12)),  # 20
        (10.5402, 5.0997, None),
        (17.8216, 2.0, (1.54814, 45.51)),
        (-380.516, d23, None),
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
