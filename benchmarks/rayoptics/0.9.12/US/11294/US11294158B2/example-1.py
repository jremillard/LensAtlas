"""US11294158B2/example-1: zoom lens, 26 elements, 80.038 to 241.714 mm, f/2.76 to 3.36. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (80.038, 2.76, 16.1, 2.787, 35.458, 19.852, 17.889),
    2: (241.714, 3.36, 5.3, 59.245, 1.115, 7.867, 7.759),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.2324088e-08, -6.8897292e-12, 8.7272717e-15, -3.7757721e-18, 6.512332e-22),
    14: (0.0, -8.9421762e-08, 1.9234241e-12, -1.1060557e-14, 4.2371881e-18, -8.9972553e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (635.85687, 2.9, (1.48749, 70.24)),  # 1
        (84.82438, 1.793, None),
        (87.86309, 8.493, (1.85, 27.03)),
        (216.23584, 5.966, None),
        (-483.34168, 2.5, (1.90265, 35.77)),  # 5
        (165.52407, 2.946, None),
        (180.3834, 10.407, (1.53775, 74.7)),
        (-198.00903, 0.12, None),
        (143.26123, 2.46, (1.80518, 25.46)),
        (104.68399, 23.548, None),  # 10
        (103.4998, 2.5, (1.84666, 23.8)),
        (78.30285, 12.975, (1.437, 95.1)),
        (-945.64008, 0.12, None),
        (78.80183, 9.269, (1.53775, 74.7)),
        (404.6401, d15, None),  # 15
        (84.74415, 7.007, (1.71736, 29.52)),
        (-105.2957, 0.91, (1.437, 95.1)),
        (64.215, 4.216, None),
        (-696.01274, 0.81, (1.804, 46.53)),
        (37.26187, 3.82, (1.80518, 25.46)),  # 20
        (73.04376, 5.685, None),
        (-56.97749, 1.0, (1.90043, 37.37)),
        (191.398, d23, None),
        (219.72433, 3.895, (1.8485, 43.79)),
        (-133.61317, 0.12, None),  # 25
        (314.2908, 4.197, (1.53775, 74.7)),
        (-100.17207, 1.31, (1.84661, 23.88)),
        (-450.2179, d28, None),
        (0.0, 1.264, None),  # 29: stop
        (101.754, 3.474, (1.56883, 56.04)),  # 30
        (-3223.3733, 0.12, None),
        (59.24167, 9.429, (1.53775, 74.7)),
        (-54.26328, 0.8, (1.90043, 37.37)),
        (122.12441, d34, None),
        (112.1881, 1.2, (1.59282, 68.62)),  # 35
        (72.07593, 7.336, (1.5927, 35.31)),
        (-69.30383, 0.12, None),
        (43.98928, 7.187, (1.53775, 74.7)),
        (-681.51453, 0.7, (1.8707, 40.73)),
        (39.63685, 3.045, None),  # 40
        (142.0902, 3.566, (1.5186, 69.89)),
        (-190.64442, 23.636, None),
        (-34.25938, 0.81, (1.55032, 75.5)),
        (286.70593, 3.044, (1.84661, 23.88)),
        (-119.04366, 1.0, None),  # 45
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 39.843, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
