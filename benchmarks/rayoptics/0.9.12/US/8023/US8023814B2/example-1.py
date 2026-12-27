"""US8023814B2/example-1: zoom lens, 18 elements, 14.492 to 135.307 mm, f/4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.4919, 4.00318, 39.8611, 0.6596, 2.8371, 18.4343, 9.4488, 2.805257),
    2: (44.3151, 5.40622, None, 22.541, 3.0868, 8.8238, 27.6589, 2.8311),
    3: (135.307, 5.99766, None, 41.6141, 6.1035, 2.7427, 41.7998, 2.866695),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.95178, 2.71746e-05, -1.19865e-08, -8.37911e-10, 5.57759e-12, -1.15782e-14),
    13: (0.0, -3.91729e-05, 1.79189e-06, -3.1308e-08, 1.39737e-10, 2.27477e-12),
    14: (-0.179163, -4.45555e-05, 2.19191e-06, -5.22554e-08, 5.17499e-10, -1.04173e-13),
    16: (0.0, -1.12821e-05, 1.40905e-07, -2.71306e-09, -7.19478e-11, -7.19829e-15),
    17: (0.0, 2.44778e-05, -3.84078e-08, 1.18435e-09, -1.10289e-10, 7.33811e-15),
    22: (0.0, 1.81139e-05, -5.84158e-08, 6.50501e-09, -6.84134e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.2916, 1.4973, (1.84666, 23.8)),  # 1
        (50.8268, 7.1018, (1.497, 81.6)),
        (-850.0152, 0.15, None),
        (47.7933, 5.1843, (1.713, 53.9)),
        (149.4707, d5, None),  # 5
        (76.0516, 0.1, (1.51358, 51.6)),
        (53.7946, 1.1, (1.883, 40.8)),
        (11.9002, 6.3073, None),
        (-20.0712, 0.8303, (1.883, 40.8)),
        (-51.3087, 0.8705, None),  # 10
        (31.5217, 3.394, (1.94595, 18)),
        (-51.5931, d12, None),
        (-19.6688, 1.2004, (1.8047, 41)),
        (129.8876, d14, None),
        (0.0, 0.8456, None),  # 15: stop
        (23.6563, 3.0298, (1.6935, 53.2)),
        (-55.4365, 2.592, None),
        (15.0864, 3.2503, (1.713, 53.9)),
        (-200.7579, 0.8102, (2.00069, 25.5)),
        (15.2607, 1.9105, None),  # 20
        (31.2749, 5.9148, (1.59201, 67)),
        (-20.3877, 0.8991, None),
        (88.685, 2.9687, (1.80518, 25.5)),
        (-13.7304, 0.8, (1.83481, 42.7)),
        (16.6551, 2.3502, None),  # 25
        (23.2778, 4.1935, (1.497, 81.6)),
        (-14.9924, 0.8, (1.83481, 42.7)),
        (-57.8016, 1.3589, None),
        (-14.16, 0.8, (1.72916, 54.7)),
        (-26.5825, 0.1, None),  # 30
        (32.3617, 3.2007, (1.5168, 64.2)),
        (-81.5546, d32, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d34, None),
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
