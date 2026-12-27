"""US12235424B2/example-1: zoom lens, 20 elements, 24.84 to 67.55 mm, f/2.93. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d25, d29, d31, d33, d37, d39
    1: (24.84, 2.92728, 41.0488, 1.0, 25.9929, 3.5926, 2.977, 11.0043, 3.5504, 18.9162, 1.657078),
    2: (
        40.8776,
        2.92703,
        None,
        13.4445,
        10.8551,
        1.5593,
        3.6205,
        12.9949,
        2.6123,
        28.9895,
        1.729068,
    ),
    3: (67.5503, 2.92709, None, 27.5307, 0.6543, 1.0, 4.8909, 16.4729, 2.6369, 38.2108, 1.733542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.277311, 5.79744e-06, -6.69046e-08, 5.10351e-10, -1.99835e-12, 3.11855e-15),
    10: (-1.0, -2.30482e-06, -7.10387e-08, 5.08729e-10, -2.06473e-12, 3.1411e-15),
    28: (1.0, -6.70134e-06, 1.60358e-07, -2.23219e-10, -1.78175e-12, 3.19782e-15),
    29: (1.0, 1.30709e-05, 1.8836e-07, -2.3032e-10, -1.1394e-12, 1.07849e-16),
    32: (-1.0, -6.49741e-05, 3.26474e-07, -1.14181e-09, 2.4279e-12, -2.35868e-15),
    33: (0.997939, -7.70073e-05, 3.236e-07, -1.22916e-09, 2.63417e-12, -2.84998e-15),
}  # fmt: skip


def rows(d6, d14, d25, d29, d31, d33, d37, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (390.1047, 1.8, (1.92286, 20.9)),  # 1
        (158.5399, 0.01, (1.56732, 42.8)),
        (158.5399, 3.5622, (1.8042, 46.5)),
        (380.9402, 0.3, None),
        (69.9519, 6.839, (1.7725, 49.6)),  # 5
        (317.492, d6, None),
        (119.0191, 1.5, (1.713, 53.9)),
        (18.5966, 11.3922, None),
        (-46.65, 1.5, (1.80998, 40.9)),
        (124.0778, 1.0662, None),  # 10
        (104.8836, 7.9601, (1.84666, 23.8)),
        (-61.0696, 3.442, None),
        (-24.337, 1.0, (1.48749, 70.4)),
        (-41.2178, d14, None),
        (0.0, 2.5, None),  # 15: stop
        (46.2057, 4.6622, (1.92286, 20.9)),
        (244.5319, 3.7297, None),
        (47.1131, 5.5575, (1.497, 81.6)),
        (-86.5145, 0.01, (1.56732, 42.8)),
        (-86.5145, 1.0, (1.92119, 24)),  # 20
        (68.7867, 0.5, None),
        (36.5554, 6.2042, (1.497, 81.6)),
        (-120.8146, 0.3659, None),
        (-89.2445, 1.0, (1.84666, 23.8)),
        (211.2796, d25, None),  # 25
        (28.4543, 8.4601, (1.55032, 75.5)),
        (-64.4603, 0.5, None),
        (344.0162, 1.8, (1.80998, 40.9)),
        (2000.0, d29, None),
        (94.1443, 1.0, (1.83481, 42.7)),  # 30
        (29.5068, d31, None),
        (44.2417, 1.5, (1.68948, 31)),
        (28.4361, d33, None),
        (55.4225, 5.6953, (1.84666, 23.8)),
        (-82.6857, 1.3097, None),  # 35
        (-160.4704, 0.2, (1.95375, 32.3)),
        (168.0432, d37, None),
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d39, None),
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
