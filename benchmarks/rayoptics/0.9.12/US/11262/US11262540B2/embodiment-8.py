"""US11262540B2/embodiment-8: miniature camera lens, 8 elements, 4.87 mm, f/1.36. RayOptics 0.9.12.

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
EPD = 4.87 / 1.36
HALF_FIELD = 21.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.028, None),  # 1: stop
    (1.934, 1.236, (1.545, 56)),
    (-13.003, 0.03, None),
    (43.718, 0.17, (1.614, 26)),
    (1.894, 0.226, None),  # 5
    (1.962, 0.27, (1.582, 30.2)),
    (3.003, 0.05, None),
    (3.234, 0.543, (1.53, 55.8)),
    (4.26, 0.698, None),
    (12.479, 0.18, (1.584, 28.2)),  # 10
    (-6.807, 0.035, None),
    (-21.586, 0.394, (1.614, 26)),
    (5.992, 0.198, None),
    (5.941, 0.601, (1.582, 30.2)),
    (2.286, 0.095, None),  # 15
    (12.07, 0.209, (1.669, 19.5)),
    (28.978, 0.3, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.258, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.40887, 2.1793e-03, 4.0592e-03, -3.4405e-03, 1.8385e-03, -4.518e-04, 3.9578e-05, 0.0),
    3: (24.806, -7.4888e-03, 3.9245e-02, -2.8167e-02, 9.6744e-03, -1.6484e-03, 1.1183e-04, 0.0),
    4: (-90.0, -9.5426e-02, 1.581e-01, -1.1192e-01, 4.3312e-02, -9e-03, 8.3006e-04, -1.396e-05),
    5: (-8.1291, 2.982e-02, -3.6952e-02, 1.1117e-01, -9.0744e-02, 2.5488e-02, 3.6688e-03, -2.1202e-03),
    6: (-15.828, 2.1306e-01, -4.5215e-01, 4.6739e-01, -2.792e-01, 8.9907e-02, -8.7261e-03, -1.02e-03),
    7: (-29.794, 1.4667e-01, -3.2185e-01, 3.6335e-01, -2.3181e-01, 7.1271e-02, -8.0636e-04, -2.5882e-03),
    8: (-0.56238, -1.7222e-04, -3.9382e-02, 1.3858e-01, -1.5548e-01, 7.5781e-02, -1.3615e-02, 0.0),
    9: (-1.7584, -3.615e-02, 3.6464e-03, 1.3204e-02, -3.9764e-02, 2.386e-02, -4.6269e-03, 0.0),
    10: (77.61, -8.9824e-02, 1.683e-02, -3.482e-01, 5.3314e-01, -3.2357e-01, 6.9518e-02, 0.0),
    11: (21.137, 2.3488e-01, -8.2089e-01, 9.521e-01, -4.7173e-01, 1.0104e-01, -7.5991e-03, 0.0),
    12: (40.565, 2.2626e-01, -8.3108e-01, 1.172e+00, -8.6223e-01, 3.3253e-01, -5.4134e-02, 0.0),
    13: (-82.8, -1.5351e-01, 9.1e-02, -1.0561e-01, 5.0282e-02, -8.3698e-03, 2.2299e-04, 0.0),
    14: (13.977, -3.8915e-01, 2.1273e-01, -3.1668e-02, -9.825e-02, 8.3916e-02, -2.5052e-02, 2.3496e-03),
    15: (-0.38327, -2.562e-01, 1.7862e-01, -1.2081e-01, 5.2131e-02, -1.2452e-02, 1.4066e-03, -4.9718e-05),
    16: (33.367, -2.8843e-02, 6.0179e-02, -8.367e-02, 5.2508e-02, -1.638e-02, 2.5226e-03, -1.5397e-04),
    17: (-82.36, -2.6637e-02, 5.2147e-02, -4.9687e-02, 2.5677e-02, -6.8438e-03, 8.875e-04, -4.3471e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
