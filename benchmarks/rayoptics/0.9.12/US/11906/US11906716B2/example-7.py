"""US11906716B2/example-7: zoom lens, 17 elements, 24.8 to 67.9 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d25, d27, d33
    1: (24.8, 2.92, 42.55, 1.8, 19.119, 9.354, 5.286, 2.861, 6.143, 11.754826),
    2: (50.0, 2.92, None, 21.061, 6.127, 3.967, 14.229, 3.58, 2.841, 23.480029),
    3: (67.9, 2.92, None, 29.93, 2.0, 1.5, 18.845, 2.713, 2.028, 28.759257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.47971e-06, -6.22095e-09, 1.44104e-11, -2.08855e-14, 2.0191e-17),
    15: (0.0, -4.50985e-06, 2.81159e-10, -2.63745e-12, -4.80538e-15, 0.0),
    27: (0.0, 1.09182e-05, -2.25976e-08, 1.43325e-10, -4.96895e-13, 6.7782e-16),
    30: (0.0, -2.19229e-06, -2.44256e-08, 6.38954e-11, -1.65927e-13, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21, d25, d27, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (189.0188, 2.5, (1.84666, 23.8)),  # 1
        (98.2637, 5.2, (1.755, 52.33)),
        (281.136, 0.2, None),
        (58.7593, 5.7, (1.7725, 49.62)),
        (135.0, d5, None),  # 5
        (221.1138, 2.0, (1.74389, 49.53)),
        (18.6091, 9.662, None),
        (-58.766, 1.3, (1.7725, 49.62)),
        (58.766, 0.506, None),
        (39.8268, 6.4, (1.72825, 28.38)),  # 10
        (-48.588, 1.773, None),
        (-26.6513, 1.3, (1.618, 63.34)),
        (-70.718, d13, None),
        (0.0, 1.702, None),  # 14: stop
        (71.3, 2.5, (1.6937, 53.32)),  # 15
        (121.5261, 0.202, None),
        (38.6117, 5.9, (1.59319, 67.9)),
        (-111.3842, d18, None),
        (66.4297, 1.3, (1.738, 32.33)),
        (19.707, 9.7, (1.49782, 82.57)),  # 20
        (-49.1811, d21, None),
        (-23.716, 1.2, (1.72047, 34.71)),
        (-55.5303, 0.2, None),
        (103.5406, 5.98, (1.59349, 67)),
        (-32.7186, d25, None),  # 25
        (-75.1626, 3.736, (1.79189, 45.04)),
        (-39.1303, d27, None),
        (-44.6016, 3.0, (1.94594, 17.98)),
        (-32.9994, 0.201, None),
        (-101.4301, 1.5, (1.85207, 40.15)),  # 30
        (85.485, 7.927, None),
        (-25.8904, 1.4, (1.58913, 61.22)),
        (-45.0397, d33, None),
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
