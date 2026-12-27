"""US12282143B2/example-27: zoom lens, 19 elements, 28.84 to 97.01 mm, f/4.12. RayOptics 0.9.12.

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
    1: (28.84, 4.12, 44.7, 1.05, 38.65, 0.99, 35.68),
    2: (97.01, 4.12, None, 38.66, 1.04, 24.56, 12.11),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.5128583e-06, -2.7016379e-09, -2.4622081e-12, 1.4084734e-14, -6.0833006e-18, -1.0167372e-21, 7.1187636e-25, -5.933384e-26, 7.55825e-29),
    9: (0.0, -3.1671216e-06, 8.6051724e-09, -1.2492822e-10, 4.6865948e-13, 3.7614098e-16, -8.9337513e-18, -1.0408259e-21, 1.7315845e-22, -3.6410574e-25),
    18: (0.0, -2.970759e-06, 5.5374546e-09, -9.8201996e-12, -4.9193655e-15, 1.0361576e-16, 4.7561923e-20, -1.6032214e-21, 5.3405325e-25, -5.0373968e-27),
    19: (0.0, 6.1101334e-06, 5.2317455e-09, -7.6146562e-12, 2.2202684e-14, 6.5400822e-18, -1.9786778e-19, -2.3874076e-22, -1.3959206e-24, -3.0188555e-27),
    28: (0.0, 8.9842902e-08, 4.0698208e-09, 1.3343618e-12, 3.2313894e-14, -1.75918e-17, 4.6925779e-20, -2.7854354e-22, 1.6887572e-25, -3.5758073e-28),
    29: (0.0, 1.165913e-06, 1.339735e-09, 7.7452704e-12, -6.2553322e-16, 4.0889655e-17, -2.2693302e-24, -1.4694192e-26, -5.0653834e-25, 8.5934207e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-376.752, 3.1001, (1.85883, 30)),  # 1
        (140.5533, 15.8315, (1.60738, 56.82)),
        (-175.7462, 0.0307, None),
        (121.2835, 4.2563, (1.8485, 43.79)),
        (220.9592, 0.0291, None),  # 5
        (75.2483, 5.7471, (1.8485, 43.79)),
        (134.5143, d7, None),
        (229.9923, 2.543, (1.85135, 40.1)),
        (21.5818, 13.8193, None),
        (-26.0832, 1.9293, (1.6956, 59.05)),  # 10
        (-3865.803, 0.3847, None),
        (-296.0684, 3.3601, (1.60738, 56.71)),
        (-43.0986, 1.5091, (1.52841, 76.45)),
        (101.1443, 0.0566, None),
        (81.8756, 5.0132, (1.5927, 35.27)),  # 15
        (-46.0643, d16, None),
        (0.0, 0.998, None),  # 17: stop
        (40.7501, 6.3577, (1.4971, 81.56)),
        (-79.3031, 4.3654, None),
        (66.2731, 1.3491, (1.95, 29.37)),  # 20
        (32.5476, 10.3051, (1.497, 81.61)),
        (-38.9623, d22, None),
        (-80.8794, 0.9991, (1.6386, 63.43)),
        (20.1634, 6.0028, (1.5927, 35.27)),
        (-50.4173, 0.0307, None),  # 25
        (-94.0657, 1.0006, (1.804, 46.6)),
        (61.4761, d27, None),
        (-162.4576, 4.6741, (1.58313, 59.38)),
        (-45.716, 0.0291, None),
        (-763.7936, 9.3848, (1.43875, 94.66)),  # 30
        (-28.681, 1.2188, None),
        (-26.6297, 3.3417, (1.68893, 31.07)),
        (-439.7506, 0.0334, None),
        (270.4077, 10.1942, (1.4139, 100.82)),
        (-37.849, 13.7468, None),  # 35
        (0.0, 4.9, (1.51633, 64.05)),
        (0.0, 38.3897, None),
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
