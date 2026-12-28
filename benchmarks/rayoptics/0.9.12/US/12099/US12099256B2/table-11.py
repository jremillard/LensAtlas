"""US12099256B2/table-11: wide-angle lens, 7 elements, 3.338 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 554.0
STOP = 1
EPD = 3.338 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.167, None),  # 1: stop
    (2.239, 0.451, (1.544, 56.114)),
    (9.451, 0.233, None),
    (-13.378, 0.387, (1.535, 55.79)),
    (-3.285, 0.08, None),  # 5
    (-3.402, 0.22, (1.671, 20.39)),
    (-9.487, 0.185, None),
    (-30.807, 0.22, (1.671, 20.39)),
    (84.233, 0.193, None),
    (-5.666, 0.902, (1.535, 55.75)),  # 10
    (-1.381, 0.08, None),
    (-3.756, 0.285, (1.544, 56.114)),
    (10.309, 0.1, None),
    (0.951, 0.506, (1.559, 41.18)),
    (0.816, 0.767, None),  # 15
    (0.0, 0.291, (1.517, 64.167)),
    (0.0, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.2075, 6.5245e-04, -5.6644e-02, 9.9965e-01, -6.3784e+00, 2.0851e+01, -3.9345e+01, 4.3184e+01, -2.5646e+01, 6.3727e+00),
    3: (-99.0, 7.8082e-03, -2.3788e-01, 1.1301e+00, -3.6566e+00, 7.3202e+00, -9.5754e+00, 8.097e+00, -4.0801e+00, 9.3218e-01),
    4: (99.0, -2.0254e-02, -1.4293e-01, 6.7509e-01, -2.4841e+00, 6.1612e+00, -9.888e+00, 9.7497e+00, -5.3522e+00, 1.2483e+00),
    5: (2.5966, -9.9469e-03, -1.1505e-01, 4.5081e-01, -9.911e-01, 1.4341e+00, -1.4132e+00, 9.6654e-01, -4.3105e-01, 9.0795e-02),
    6: (0.772, 6.0212e-14, -1.2146e-12, 8.7387e-12, -3.1717e-11, 6.5724e-11, -8.1244e-11, 5.9297e-11, -2.3589e-11, 3.9442e-12),
    7: (12.674, -5.6509e-03, 3.8013e-02, -6.99e-02, -6.6236e-02, 3.7616e-01, -5.3381e-01, 3.7392e-01, -1.3422e-01, 1.994e-02),
    8: (-86.772, -3.4034e-02, -2.0853e-01, 6.34e-01, -1.6158e+00, 2.5426e+00, -2.4186e+00, 1.4044e+00, -4.687e-01, 6.9308e-02),
    9: (99.0, -1.3048e-02, -1.011e-01, 2.2176e-01, -3.9399e-01, 4.1925e-01, -2.5179e-01, 8.4174e-02, -1.4633e-02, 1.0543e-03),
    10: (7.9116, -3.2175e-02, -5.7919e-02, 3.0356e-01, -4.2704e-01, 2.9147e-01, -9.829e-02, 9.7637e-03, 2.9134e-03, -6.541e-04),
    11: (-2.3106, -1.3171e-01, 2.3628e-01, -3.2033e-01, 3.0016e-01, -1.9357e-01, 8.4832e-02, -2.464e-02, 4.3556e-03, -3.5197e-04),
    12: (-88.521, 1.4715e-01, -3.7425e-02, -3.1562e-02, 2.9739e-02, -1.2784e-02, 3.2625e-03, -4.947e-04, 4.085e-05, -1.4089e-06),
    13: (5.6345, 1.638e-01, -1.0497e-01, 4.0088e-02, -1.1823e-02, 2.6708e-03, -4.2807e-04, 4.4151e-05, -2.5762e-06, 6.4059e-08),
    14: (-4.5587, 4.0702e-02, -8.957e-02, 4.7631e-02, -1.3416e-02, 2.2505e-03, -2.312e-04, 1.4268e-05, -4.8575e-07, 7.0107e-09),
    15: (-2.7809, -2.6248e-02, -1.8399e-02, 1.329e-02, -4.113e-03, 7.2064e-04, -7.5443e-05, 4.6711e-06, -1.5772e-07, 2.2364e-09),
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
