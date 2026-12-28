"""US12099256B2/table-7: wide-angle lens, 7 elements, 3.9 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 502.0
STOP = 1
EPD = 3.9 / 1.75
HALF_FIELD = 45.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.249, None),  # 1: stop
    (2.093, 0.526, (1.544, 56.114)),
    (11.226, 0.189, None),
    (-12.677, 0.389, (1.535, 55.79)),
    (-4.262, 0.094, None),  # 5
    (-4.602, 0.22, (1.671, 20.39)),
    (-9.213, 0.175, None),
    (-26.768, 0.29, (1.671, 20.39)),
    (-19.062, 0.243, None),
    (-3.863, 0.892, (1.573, 35.91)),  # 10
    (-1.352, 0.08, None),
    (-4.516, 0.378, (1.671, 20.39)),
    (11.077, 0.308, None),
    (1.44, 0.474, (1.534, 55.77)),
    (0.913, 0.545, None),  # 15
    (0.0, 0.264, (1.517, 64.167)),
    (0.0, 0.344, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.62616, 4.0033e-03, -1.1137e-01, 7.0776e-01, -2.5438e+00, 5.2637e+00, -6.5602e+00, 4.8445e+00, -1.9555e+00, 3.3267e-01),
    3: (21.015, -2.0574e-02, -1.3021e-01, 6.5259e-01, -2.0753e+00, 4.0189e+00, -4.8484e+00, 3.5522e+00, -1.4478e+00, 2.5329e-01),
    4: (87.01, -3.0696e-02, -4.0204e-02, 1.8894e-01, -4.0331e-01, 4.8112e-01, -3.001e-01, 7.8169e-02, 0.0, 0.0),
    5: (4.353, -3.3562e-02, -6.676e-02, 2.8592e-01, -5.673e-01, 5.9686e-01, -3.2808e-01, 7.3828e-02, 0.0, 0.0),
    6: (0.072692, 1.3336e-03, 1.875e-02, -2.729e-01, 1.2702e+00, -3.0257e+00, 4.1209e+00, -3.251e+00, 1.3852e+00, -2.469e-01),
    7: (0.024025, 4.9028e-03, -1.7125e-02, -1.9715e-02, 2.1705e-01, -5.0523e-01, 5.785e-01, -3.5734e-01, 1.1315e-01, -1.4253e-02),
    8: (-97.216, -8.676e-02, -7.0786e-02, 3.4352e-01, -1.1307e+00, 2.2609e+00, -2.8197e+00, 2.104e+00, -8.5006e-01, 1.4311e-01),
    9: (91.335, -6.1108e-02, -1.9691e-01, 9.4927e-01, -2.2287e+00, 3.1946e+00, -2.9051e+00, 1.6176e+00, -4.9929e-01, 6.5167e-02),
    10: (7.7234, -8.8376e-02, -9.2995e-02, 7.411e-01, -1.4459e+00, 1.6377e+00, -1.1757e+00, 5.1425e-01, -1.2179e-01, 1.1544e-02),
    11: (-3.2458, -9.1355e-02, 1.3867e-01, -1.2801e-01, 4.7604e-02, 2.2383e-02, -3.3293e-02, 1.5511e-02, -3.405e-03, 2.9695e-04),
    12: (-28.897, 1.6144e-01, -7.3254e-02, -3.9116e-02, 5.6095e-02, -3.004e-02, 9.3315e-03, -1.7536e-03, 1.8507e-04, -8.4033e-06),
    13: (12.769, 1.5242e-01, -1.2157e-01, 4.6369e-02, -1.0667e-02, 1.4197e-03, -8.4315e-05, -2.1653e-06, 5.6767e-07, -2.2081e-08),
    14: (-7.8109, -6.016e-02, -9.3298e-03, 1.9155e-02, -9.7708e-03, 2.6443e-03, -4.1222e-04, 3.7154e-05, -1.8037e-06, 3.6578e-08),
    15: (-4.0327, -5.5101e-02, 8.2926e-03, 3.0001e-03, -2.2039e-03, 5.6993e-04, -7.8718e-05, 6.1504e-06, -2.5601e-07, 4.4041e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
