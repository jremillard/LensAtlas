"""US12061324B2/example-7: zoom lens, 16 elements, 4.397 to 250.201 mm, f/3.35 to 7.17. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d25, d28, d32
    1: (4.397, 3.354, 43.6, 0.5, 43.318, 1.0, 8.806, 5.59, 0.600044),
    2: (12.677, 4.256, None, 18.809, 19.648, 4.13, 8.909, 10.542, 0.59914),
    3: (250.201, 7.172, None, 61.777, 0.833, 8.17, 27.759, 3.684, 0.598557),
}

ASPHERES = {  # surface: K, A4, A6
    16: (-0.532, -1.37799e-06, -2.97638e-08),
    17: (0.0, 7.52375e-05, -3.72394e-07),
    26: (0.0, 2.3597e-05, 1.60894e-07),
}  # fmt: skip


def rows(d7, d14, d22, d25, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (233.16059, 1.8, (1.8044, 39.61)),  # 1
        (63.31232, 5.65, (1.437, 95.1)),
        (-315.75938, 0.2, None),
        (75.70769, 3.5, (1.49782, 82.57)),
        (509.5212, 0.2, None),  # 5
        (54.53234, 4.1, (1.49782, 82.57)),
        (394.77865, d7, None),
        (1001.5272, 1.0, (1.788, 47.35)),
        (8.03857, 4.5, None),
        (-24.83933, 0.9, (1.83481, 42.73)),  # 10
        (53.48225, 0.2, None),
        (17.37996, 3.0, (1.92286, 20.88)),
        (-72.51614, 0.9, (1.91082, 35.25)),
        (48.65649, d14, None),
        (0.0, 0.75, None),  # 15: stop
        (10.27226, 2.5, (1.55332, 71.68)),
        (-59.97135, 0.2, None),
        (10.93597, 2.1, (1.49782, 82.57)),
        (1249.1187, 0.8, (1.883, 40.66)),
        (8.89183, 0.65, None),  # 20
        (27.0831, 1.9, (1.48749, 70.32)),
        (-18.25921, d22, None),
        (73.43106, 1.2, (1.79504, 28.69)),
        (-179.22763, 0.6, (1.66501, 53.81)),
        (15.48596, d25, None),  # 25
        (17.31291, 3.05, (1.62299, 58.12)),
        (-12.30844, 0.8, (1.834, 37.18)),
        (-65.03803, d28, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 1.348, None),  # 30
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d32, None),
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
