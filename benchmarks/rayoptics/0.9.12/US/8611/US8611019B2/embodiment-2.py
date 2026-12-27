"""US8611019B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (14.4901, 3.64081, 40.5875, 17.8921, 1.9455, 5.0392, 14.198367),
    2: (24.2339, 5.30486, None, 6.8972, 8.0042, 5.1016, 14.197927),
    3: (40.5297, 5.82465, None, 0.6, 17.2454, 7.0316, 14.19646),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.16616e-04, -1.38234e-06, 4.73937e-09, -3.50222e-12),
    2: (0.0, -4.22393e-05, 1.37632e-06, -2.56086e-08, -5.90837e-11),
    3: (0.0, -2.71218e-04, 1.46041e-06, 0.0, 0.0),
    4: (0.0, -2.53967e-04, 1.04442e-06, 0.0, 0.0),
    5: (0.0, -6.10941e-05, -5.00881e-08, 0.0, 0.0),
    6: (0.0, 8.03906e-05, -3.33192e-07, 1.47634e-08, -2.38817e-10),
    11: (0.0, -1.28225e-05, -7.75636e-07, 1.1604e-07, -3.38437e-09),
    14: (0.0, -2.06078e-04, 1.24914e-07, 0.0, 0.0),
    15: (0.0, -1.99722e-04, 1.55812e-07, 0.0, 0.0),
    16: (0.0, -2.26025e-05, 1.79648e-07, -1.0613e-09, 3.25934e-12),
    17: (0.0, -3.48646e-05, 1.34307e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1182.9918, 0.8, (1.772, 50)),  # 1
        (9.8626, 3.7899, None),
        (15.5744, 1.7426, (2.0017, 20.6)),
        (23.531, d4, None),
        (10.9717, 2.3347, (1.69385, 53.1)),  # 5
        (-46.7463, 1.3858, None),
        (0.0, 2.0, None),  # 7: stop
        (80.7697, 0.4, (1.85026, 32.3)),
        (6.7699, 2.7255, (1.497, 81.6)),
        (-14.4416, 0.5, None),  # 10
        (-55.0692, 1.1761, (1.81, 41)),
        (-22.162, 0.3, (1.48749, 70.4)),
        (44.2894, d13, None),
        (1000.0, 0.6, (1.772, 50)),
        (15.3876, d15, None),  # 15
        (39.2079, 3.7385, (1.854, 40.4)),
        (-46.8985, d17, None),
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
