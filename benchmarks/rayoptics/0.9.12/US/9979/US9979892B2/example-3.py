"""US9979892B2/example-3: zoom lens, 24 elements, 10.21 to 117.8 mm, f/1.87 to 1.82. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d19, d28, d35, d40, d45
    1: (10.21, 1.87, 38.09, 1.3, 144.75, 45.3, 2.18, 1.0),
    2: (62.41, 1.9, 7.3, 97.61, 12.46, 58.99, 12.79, 12.68),
    3: (117.8, 1.82, 3.89, 120.22, 3.81, 59.99, 7.41, 3.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0670668, -1.67423e-06, 6.77529e-11, -5.26423e-12, 3.45588e-15),
    30: (0.0, -1.23692e-06, -9.05649e-11, -2.04338e-13, 0.0),
    43: (0.0, 9.51534e-07, 5.18087e-10, 1.65307e-13, 2.7047e-16),
}  # fmt: skip


def rows(d19, d28, d35, d40, d45):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (361.696, 3.8, (1.7725, 49.6)),  # 1
        (133.554, 25.16, None),
        (-686.009, 3.3, (1.713, 53.9)),
        (257.032, 20.25, None),
        (-302.504, 3.2, (1.62588, 35.7)),  # 5
        (157.527, 0.2, None),
        (159.231, 25.39, (1.84666, 23.8)),
        (-461.321, 5.0, None),
        (1924.191, 17.34, (1.497, 81.5)),
        (-192.662, 0.5, None),  # 10
        (304.32, 24.2, (1.497, 81.5)),
        (-136.783, 3.6, (1.7552, 27.5)),
        (-9381.687, 21.93, None),
        (4350.218, 11.2, (1.497, 81.5)),
        (-194.249, 0.2, None),  # 15
        (172.595, 8.7, (1.43387, 95.1)),
        (593.983, 0.2, None),
        (115.276, 9.89, (1.43387, 95.1)),
        (300.0, d19, None),
        (116.18, 1.8, (1.7725, 49.6)),  # 20
        (30.08, 11.75, None),
        (-41.394, 1.8, (1.5924, 68.3)),
        (134.631, 0.05, (1.61937, 19.2)),
        (68.092, 8.28, None),
        (-53.424, 2.95, (1.5924, 68.3)),  # 25
        (-77.843, 0.0, None),
        (207.766, 6.73, (1.76182, 26.6)),
        (-72.915, d28, None),
        (0.0, 1.7, None),  # 29: stop
        (86.033, 3.57, (1.497, 81.5)),  # 30
        (957.032, 1.02, None),
        (257.468, 3.81, (1.76182, 26.6)),
        (-168.024, 0.1, None),
        (-255.067, 2.0, (1.7725, 49.6)),
        (108.09, d35, None),  # 35
        (396.052, 6.44, (1.618, 63.3)),
        (-78.716, 0.2, None),
        (343.311, 2.0, (1.7859, 44.2)),
        (43.519, 10.41, (1.497, 81.5)),
        (-161.27, d40, None),  # 40
        (-208.053, 8.56, (1.497, 81.5)),
        (-37.341, 1.8, (1.7725, 49.6)),
        (-232.948, 0.2, None),
        (74.674, 13.34, (1.43387, 95.1)),
        (-46.845, d45, None),  # 45
        (0.0, 50.0, (1.6968, 55.5)),
        (0.0, 19.0, (1.51633, 64.2)),
        (0.0, 18.93, None),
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
