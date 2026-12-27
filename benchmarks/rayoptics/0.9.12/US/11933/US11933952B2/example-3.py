"""US11933952B2/example-3: zoom lens, 22 elements, 20.64 to 49.75 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d17, d24, d30
    1: (20.64, 2.76, 49.9, 19.61, 26.7, 1.49, 15.11),
    2: (24.61, 2.76, None, 12.35, 25.35, 11.9, 13.31),
    3: (29.35, 2.76, None, 7.9, 21.6, 22.53, 10.88),
    4: (49.75, 2.76, None, 4.85, 0.97, 55.74, 1.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.8474103e-06, -4.516131e-10, 1.1851298e-13, 2.6486862e-18),
    3: (0.0, -7.3163272e-07, 8.9393268e-11, 6.080264e-14, -9.4806063e-17),
    16: (0.0, 4.2073735e-07, 2.3933164e-11, 2.8464856e-13, -1.3886919e-16),
    40: (0.0, 3.5982688e-06, 2.0335853e-09, -4.1062709e-12, 6.2255034e-15),
}  # fmt: skip


def rows(d15, d17, d24, d30):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (172.5204, 1.99, (1.73687, 54.31)),  # 1
        (36.8252, 18.68, None),
        (363.9507, 1.99, (1.75873, 27.06)),
        (87.7787, 10.74, None),
        (-95.1319, 2.37, (1.73236, 44.94)),  # 5
        (-699.6016, 5.02, (1.83397, 24.86)),
        (-102.9688, 2.35, None),
        (-79.3675, 2.06, (1.437, 95.1)),
        (1035.9376, 1.0, None),
        (243.8766, 7.61, (1.62987, 35.84)),  # 10
        (-105.1805, 0.12, None),
        (132.7839, 1.5, (1.8995, 21.48)),
        (84.8779, 6.62, None),
        (85.1762, 1.49, (1.75048, 27.52)),
        (58.2589, d15, None),  # 15
        (147.8038, 3.42, (1.883, 40.76)),
        (1636.933, d17, None),
        (440.5701, 4.0, (1.58112, 61.88)),
        (-104.3743, 1.37, (1.85, 27.03)),
        (-310.4428, 0.11, None),  # 20
        (81.74, 4.13, (1.497, 81.61)),
        (848.0321, 11.67, None),
        (83.3225, 5.86, (1.497, 81.61)),
        (-214.0866, d24, None),
        (0.0, 1.86, None),  # 25: stop
        (88.925, 4.49, (1.84652, 22.7)),
        (-48.0783, 1.0, (1.86406, 41.59)),
        (85.4545, 4.41, None),
        (-39.1651, 1.0, (1.9, 38)),
        (-648.3566, d30, None),  # 30
        (242.2043, 0.99, (1.83039, 43.31)),
        (42.4613, 9.4, (1.59282, 68.62)),
        (-49.4972, 0.11, None),
        (56.3577, 9.76, (1.497, 81.61)),
        (-54.9337, 2.0, None),  # 35
        (58.4487, 3.81, (1.58643, 61.68)),
        (241.1359, 2.99, None),
        (-115.7992, 1.49, (1.8, 29.84)),
        (41.5952, 5.17, (1.437, 95.1)),
        (5873.8931, 47.34, None),  # 40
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
