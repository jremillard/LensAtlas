"""US10620402B2/embodiment-1: miniature camera lens, 7 elements, 3.679 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.679 / 1.9
HALF_FIELD = 38.01

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.235, None),  # 1: stop
    (2.112, 0.467, (1.713, 53.8)),
    (5.472, 0.02, None),
    (2.533, 0.246, (1.661, 20.4)),
    (2.099, 0.469, None),  # 5
    (-7.353, 0.226, (1.64, 23.5)),
    (-6.206, 0.016, None),
    (-14.681, 0.975, (1.545, 54.6)),
    (-238.343, 0.024, None),
    (11.328, 0.255, (1.64, 23.5)),  # 10
    (3.927, 0.129, None),
    (2.326, 0.543, (1.713, 53.8)),
    (-6.0, 0.589, None),
    (-11.83704843, 0.245, (1.535, 56.1)),
    (1.847720845, 0.236, None),  # 15
    (0.0, 0.11, (1.713, 53.83)),
    (0.0, 0.486, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.16308, -3.4164e-04, 1.3008e-01, -5.1331e-01, 1.2695e+00, -1.9529e+00, 1.9191e+00, -1.1453e+00, 3.6311e-01, -4.1093e-02),
    3: (-378.31, -6.5354e-02, 3.2803e-01, -9.3465e-01, 2.4918e+00, -4.9418e+00, 6.4675e+00, -5.2683e+00, 2.4448e+00, -4.9342e-01),
    4: (-52.423, -8.1686e-02, 3.783e-01, -1.6215e+00, 5.7378e+00, -1.3846e+01, 2.1335e+01, -2.0181e+01, 1.068e+01, -2.4136e+00),
    5: (2.1978, -1.5045e-01, 4.2005e-02, -6.4513e-02, 2.7575e-01, -8.6773e-01, 1.0946e+00, -5.7495e-01, -3.526e-02, 1.1246e-01),
    6: (0.0, -1.4384e-01, -7.4551e-02, -2.8671e-04, 1.0109e-01, -2.9496e-01, 2.3975e-01, 3.9138e-02, -1.0061e-01, 4.4067e-02),
    7: (-128.12, -6.5458e-02, -2.5004e-01, 5.2339e-01, -1.4166e+00, 3.2597e+00, -4.7733e+00, 4.1498e+00, -1.9014e+00, 3.5015e-01),
    8: (-4167.4, 4.2944e-02, -1.0148e-01, 4.35e-02, -5.0241e-03, 1.288e-02, -5.8748e-03, 0.0, 0.0, 0.0),
    9: (20996.0, -1.993e-01, 3.143e-02, -3.6776e-03, 7.1368e-03, -4.0424e-03, 1.008e-03, 0.0, 0.0, 0.0),
    10: (0.0, -2.0635e-01, 6.5309e-02, -7.0646e-03, 4.4274e-03, 4.3017e-04, -5.0313e-04, 0.0, 0.0, 0.0),
    11: (-116.9, -1.2621e-01, 8.6735e-02, -7.5471e-02, 8.5021e-02, -5.7314e-02, 1.9953e-02, -2.7769e-03, -1.7658e-04, 6.7217e-05),
    12: (-45.682, 1.2803e-01, -3.1193e-01, 4.1527e-01, -3.559e-01, 1.8351e-01, -5.4484e-02, 8.1359e-03, -4.1669e-04, -5.6845e-07),
    13: (0.0, 5.5502e-02, -1.6628e-03, -1.8696e-02, 6.695e-03, -4.9244e-04, -2.3028e-04, 5.6925e-05, -1.9742e-06, -3.1633e-07),
    14: (22.772, -2.3277e-01, 1.3505e-01, -4.3083e-02, 8.0926e-03, -7.0084e-04, 5.0157e-05, -1.1573e-05, -1.1493e-06, 3.9779e-07),
    15: (-0.96475, -2.6757e-01, 1.6827e-01, -8.1411e-02, 2.6652e-02, -5.5734e-03, 6.923e-04, -4.3608e-05, 6.8971e-07, 3.0801e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
