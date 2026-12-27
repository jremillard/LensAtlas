"""US12282143B2/example-23: zoom lens, 19 elements, 28.84 to 97.01 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d16, d22, d27
    1: (28.84, 4.12, 44.8, 1.09, 37.98, 0.95, 37.68),
    2: (97.01, 4.12, None, 38.04, 1.03, 24.62, 14.01),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.9241147e-06, -2.7243038e-09, -2.4886719e-12, 1.407599e-14, -6.0858549e-18, -1.0188694e-21, 7.1249816e-25, -5.9331999e-26, 7.5569753e-29),
    9: (0.0, -3.7214005e-06, 8.5517792e-09, -1.2453628e-10, 4.6878716e-13, 3.7616998e-16, -8.9337508e-18, -9.9147945e-22, 1.7315999e-22, -3.6410575e-25),
    18: (0.0, -2.5817538e-06, 5.6141396e-09, -9.849119e-12, -5.4388855e-15, 1.0344786e-16, 4.7558515e-20, -1.6393251e-21, 5.3677247e-25, -5.0373693e-27),
    19: (0.0, 6.3751967e-06, 5.1498213e-09, -7.5693083e-12, 2.27928e-14, 8.7594457e-18, -2.3943175e-19, -2.114686e-22, -1.3762022e-24, -3.0189195e-27),
    28: (0.0, -3.6887868e-07, 4.156664e-09, 1.432746e-12, 3.2769979e-14, -1.6892785e-17, 4.6925326e-20, -2.9506836e-22, 1.6936147e-25, -3.5757691e-28),
    29: (0.0, 8.4037788e-07, 1.3344489e-09, 7.726614e-12, -8.5532059e-16, 4.0572014e-17, -1.9206017e-24, -1.5042686e-26, -4.9214265e-25, 7.5135974e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-259.6944, 3.0996, (1.85883, 30)),  # 1
        (168.0591, 14.0406, (1.5947, 64.51)),
        (-163.3222, 0.0304, None),
        (147.1125, 5.5652, (1.8539, 42.46)),
        (579.3515, 0.0301, None),  # 5
        (71.2899, 6.0343, (1.80445, 47.54)),
        (124.8413, d7, None),
        (216.179, 2.4994, (1.85135, 40.1)),
        (20.4657, 12.859, None),
        (-25.5349, 2.4058, (1.6956, 59.05)),  # 10
        (3852.9446, 0.4277, None),
        (-345.1609, 3.4895, (1.68545, 45.01)),
        (-41.953, 1.51, (1.55385, 71.72)),
        (105.4021, 0.0757, None),
        (78.5567, 5.3283, (1.59275, 38.91)),  # 15
        (-47.2096, d16, None),
        (0.0, 1.0001, None),  # 17: stop
        (40.1045, 6.0396, (1.4971, 81.56)),
        (-84.604, 4.639, None),
        (71.3334, 1.3503, (1.92, 32.57)),  # 20
        (31.9398, 10.302, (1.497, 81.61)),
        (-38.6082, d22, None),
        (-87.2915, 1.0009, (1.63326, 58.73)),
        (20.4266, 5.3817, (1.60985, 37.02)),
        (-54.2621, 0.0292, None),  # 25
        (-84.1579, 1.0, (1.71006, 56)),
        (54.2609, d27, None),
        (-98.2028, 4.9714, (1.58313, 59.38)),
        (-41.727, 0.2097, None),
        (141.424, 9.7551, (1.54889, 72.48)),  # 30
        (-32.3142, 0.7359, None),
        (-30.1468, 1.8025, (1.90167, 34.03)),
        (155.7966, 0.6769, None),
        (92.4709, 11.5879, (1.50686, 78.94)),
        (-40.2235, 13.7468, None),  # 35
        (0.0, 4.9, (1.51633, 64.05)),
        (0.0, 37.4461, None),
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
