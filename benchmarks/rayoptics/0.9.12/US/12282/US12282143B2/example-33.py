"""US12282143B2/example-33: zoom lens, 18 elements, 28.85 to 97.03 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d26
    1: (28.85, 4.12, 43.5, 0.82, 42.33, 0.35, 43.44),
    2: (97.03, 4.12, None, 42.46, 0.69, 24.87, 18.91),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 4.3692613e-06, -2.6865472e-09, -2.5111364e-12, 1.3881439e-14, -5.8523359e-18, -1.0230209e-21, 7.1475116e-25, -5.9332729e-26, 7.533384e-29),
    9: (0.0, -4.1313415e-06, 8.3627354e-09, -1.2432636e-10, 4.6778276e-13, 3.7614403e-16, -8.9337271e-18, -9.7122246e-22, 1.7358346e-22, -3.6429866e-25),
    17: (0.0, -2.4081554e-06, 5.5641076e-09, -9.5864819e-12, -5.5501887e-15, 1.0243844e-16, 4.7574354e-20, -1.7098191e-21, 5.8397617e-25, -5.0397768e-27),
    18: (0.0, 6.9887568e-06, 5.1039789e-09, -7.597274e-12, 2.177689e-14, 7.3613874e-18, -2.3711931e-19, -2.5578874e-22, -1.4231512e-24, -3.0018616e-27),
    27: (0.0, 1.3877975e-06, 4.0476233e-09, 5.8046195e-13, 3.2051933e-14, -1.9552244e-17, 4.694046e-20, -2.6053796e-22, 1.6948421e-25, -3.5871792e-28),
    28: (0.0, 3.0508337e-06, 1.1544429e-09, 7.9196123e-12, -1.0673389e-15, 3.9942572e-17, 1.0652e-23, -1.4834046e-26, -4.8468062e-25, 7.425058e-29),
}  # fmt: skip


def rows(d7, d15, d21, d26):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-252.0263, 3.1009, (1.85883, 30)),  # 1
        (239.266, 13.0409, (1.5995, 65.57)),
        (-159.5598, 0.0307, None),
        (136.1735, 5.0088, (1.8485, 43.79)),
        (344.8798, 0.03, None),  # 5
        (80.7376, 5.6994, (1.755, 52.34)),
        (150.5557, d7, None),
        (478.469, 2.5006, (1.85135, 40.1)),
        (20.8182, 16.2759, None),
        (-21.651, 1.4991, (1.6956, 59.05)),  # 10
        (-103.7154, 0.1347, None),
        (-94.329, 2.0196, (1.497, 81.61)),
        (-1830.8046, 0.1012, None),
        (244.9232, 5.4002, (1.5927, 35.27)),
        (-30.9533, d15, None),  # 15
        (0.0, 1.4238, None),  # 16: stop
        (41.0243, 6.9538, (1.4971, 81.56)),
        (-76.047, 3.73, None),
        (84.6571, 2.8839, (1.9165, 31.6)),
        (33.0459, 11.6566, (1.497, 81.61)),  # 20
        (-36.4946, d21, None),
        (-98.5607, 0.9991, (1.6516, 58.62)),
        (21.8344, 4.6424, (1.61293, 36.96)),
        (-72.4651, 0.0307, None),
        (-197.473, 1.0008, (1.6968, 55.53)),  # 25
        (50.8047, d26, None),
        (-124.1389, 5.9878, (1.4588, 89.95)),
        (-33.2366, 0.0303, None),
        (178.1706, 14.3889, (1.5941, 60.47)),
        (-24.8161, 1.7991, (1.9165, 31.6)),  # 30
        (-224.9662, 10.0023, None),
        (-64.7537, 5.578, (1.43875, 94.66)),
        (-35.0766, 13.7468, None),
        (0.0, 4.9, (1.51633, 64.14)),
        (0.0, 20.1544, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
