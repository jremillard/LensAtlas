"""US12282143B2/example-32: zoom lens, 17 elements, 28.85 to 97.04 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d19, d24
    1: (28.85, 4.12, 43.5, 1.69, 42.48, 0.96, 42.65),
    2: (97.04, 4.12, None, 43.21, 0.96, 23.95, 19.66),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 4.2784592e-06, -2.9860929e-09, -2.7794238e-12, 1.5011578e-14, -7.3855607e-18, -9.1685263e-22, 7.4447645e-25, -5.9338918e-26, 6.9935309e-29),
    9: (0.0, -4.6322524e-06, 8.9495978e-09, -1.2931937e-10, 4.8042022e-13, 3.7592881e-16, -8.9338202e-18, -9.5299913e-22, 1.7340332e-22, -3.6394312e-25),
    15: (0.0, -2.1792918e-06, 5.4922429e-09, -9.6249838e-12, -5.8279942e-15, 1.0665811e-16, 4.7622154e-20, -1.7364075e-21, 6.8323788e-25, -5.0299007e-27),
    16: (0.0, 6.7380532e-06, 5.2689472e-09, -7.6863183e-12, 1.9598207e-14, 8.6871204e-18, -1.6562622e-19, -4.0405838e-22, -1.5059117e-24, -2.999476e-27),
    25: (0.0, 2.1257068e-06, 4.3540244e-09, -4.1080949e-13, 3.1105236e-14, -1.5321421e-17, 4.6950568e-20, -3.2107031e-22, 1.6949513e-25, -3.6022731e-28),
    26: (0.0, 2.5485788e-06, 9.5783631e-10, 8.0677097e-12, -1.0010975e-15, 3.3362503e-17, 9.4396782e-23, -1.7161923e-26, -5.8172147e-25, 1.9402394e-28),
}  # fmt: skip


def rows(d7, d13, d19, d24):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-343.0311, 3.0991, (1.85883, 30)),  # 1
        (210.722, 11.8039, (1.5995, 65.57)),
        (-178.513, 0.0291, None),
        (188.5661, 3.9465, (1.8485, 43.79)),
        (468.0297, 0.0302, None),  # 5
        (73.9577, 6.4802, (1.755, 52.34)),
        (136.8617, d7, None),
        (1191.9751, 2.4991, (1.85135, 40.1)),
        (21.1137, 15.9446, None),
        (-22.1941, 1.5829, (1.6956, 59.05)),  # 10
        (3431.8087, 0.4268, None),
        (186.7509, 6.0157, (1.5927, 35.27)),
        (-29.2807, d13, None),
        (0.0, 2.0069, None),  # 14: stop
        (40.4645, 6.6875, (1.4971, 81.56)),  # 15
        (-85.6697, 3.5552, None),
        (62.8752, 3.0, (1.9165, 31.6)),
        (29.6012, 10.988, (1.497, 81.61)),
        (-37.9475, d19, None),
        (-50.6162, 0.9992, (1.6516, 58.62)),  # 20
        (25.4329, 4.8781, (1.61293, 36.96)),
        (-44.2182, 0.0291, None),
        (-412.753, 0.9991, (1.6968, 55.53)),
        (40.225, d24, None),
        (-52.1582, 3.5246, (1.4588, 89.95)),  # 25
        (-33.8874, 0.7957, None),
        (95.3879, 15.1013, (1.5941, 60.47)),
        (-28.9436, 1.8567, (1.9165, 31.6)),
        (-834.8994, 0.258, None),
        (930.3977, 7.6504, (1.43875, 94.66)),  # 30
        (-46.6352, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 31.076, None),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
