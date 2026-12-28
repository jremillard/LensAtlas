"""US9857574B2/example-2: zoom lens, 13 elements, 9.498 to 87.804 mm, f/3.42 to 6.65. RayOptics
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
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23, d25
    1: (9.4983, 3.42136, 40.3572, 0.5, 17.6258, 3.6167, 2.9824, 8.6993, 2.041598),
    2: (28.6903, 5.44159, 13.0953, 5.8582, 6.0853, 9.2648, 16.6444, 6.0844, 1.985452),
    3: (87.8039, 6.64748, 5.0525, 23.6873, 1.0, 10.7131, 24.704, 2.0, 1.962511),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.5085e-06, -2.96109e-09, 3.23672e-11, -1.45128e-13),
    5: (0.0, -4.028e-05, 8.34074e-07, -2.64244e-09, -2.87833e-11),
    6: (-0.101889, -2.63918e-05, 7.97351e-07, 3.47456e-09, 9.03373e-10),
    12: (0.0, 5.03644e-05, -2.5038e-06, 1.58315e-07, -6.80467e-09),
    13: (0.0, 1.67039e-04, -4.25903e-06, 9.26796e-08, -6.34494e-09),
    19: (0.0, 2.53855e-04, 9.92826e-06, 3.56871e-08, 8.77237e-09),
    20: (0.0, 1.10249e-04, 1.43014e-05, -1.88663e-07, -1.30322e-08),
    21: (0.0, 1.66305e-04, 1.29294e-05, -1.23391e-07, -1.29408e-08),
    22: (0.0, 6.40191e-05, -1.21301e-06, 3.60835e-09, 1.20791e-10),
    23: (0.0, 1.32118e-04, -1.83589e-06, 1.55435e-10, 1.72559e-10),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.3536, 0.7, (1.92286, 20.9)),  # 1
        (21.2015, 0.005, (1.56732, 42.8)),
        (21.2015, 4.2756, (1.58575, 59.5)),
        (-309.0602, d4, None),
        (1313.4657, 0.7, (1.80755, 40.9)),  # 5
        (9.0776, 3.693, None),
        (-15.6614, 0.5, (1.83481, 42.7)),
        (70.4491, 0.15, None),
        (26.7646, 1.3927, (1.94595, 18)),
        (-63.5628, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (9.7782, 2.3236, (1.58575, 59.5)),
        (-423.052, 0.15, None),
        (8.4784, 1.788, (1.497, 81.6)),
        (25.4517, 0.005, (1.56732, 42.8)),  # 15
        (25.4517, 0.5, (1.80518, 25.5)),
        (8.5067, 1.4244, None),
        (44.0427, 1.0194, (1.5441, 55.6)),
        (-27.8564, d19, None),
        (-169.1446, 0.55, (1.5441, 55.6)),  # 20
        (18.6724, d21, None),
        (490.3551, 2.8187, (1.51443, 63.3)),
        (-20.1764, d23, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
