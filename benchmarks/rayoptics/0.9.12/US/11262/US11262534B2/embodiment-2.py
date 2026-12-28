"""US11262534B2/embodiment-2: miniature camera lens, 6 elements, 3.697 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.697 / 2.4
HALF_FIELD = 40.615

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (5.175, 0.25, (1.5439, 55.95)),
    (8.625, 0.03, None),
    (1.592, 0.444, (1.5439, 55.95)),
    (3.32, 0.148, None),  # 5
    (-6.578, 0.518, (1.5439, 55.95)),
    (-1.247, 0.199, None),
    (-1.07, 0.417, (1.6713, 19.24)),
    (-13.331, 0.06, None),
    (7.156, 0.514, (1.6713, 19.24)),  # 10
    (-2.362, 0.916, None),
    (-17.603, 0.3, (1.6397, 23.53)),
    (2.206, 0.067, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.69, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (4.0, 1.5636e-02, 6.938e-02, -2.8075e-02, -4.9909e-02, 2.347e-01, 1.592e-01, -4.5507e-01, 0.0, 0.0),
    3: (0.0, -5.6024e-02, 3.392e-01, -1.5549e-01, 1.5976e-01, -6.1572e-03, -2.2836e-04, -5.9592e-04, 0.0, 0.0),
    4: (0.0, -1.5884e-01, 1.5368e-01, 2.648e-02, -3.2061e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.4401e-01, -1.3617e-01, -9.4182e-01, 1.8886e+00, -8.403e-01, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.9188e-01, 1.0667e-02, -1.0544e+00, 2.2262e+00, -2.5511e-01, -7.3466e-01, 0.0, 0.0, 0.0),
    7: (-0.81348, 2.0217e-01, -5.5272e-01, 1.1747e+00, -1.3018e+00, 5.7429e-01, -2.9226e-02, 0.0, 0.0, 0.0),
    8: (0.32759, 5.8524e-01, -1.1512e+00, 1.7529e+00, -1.4301e-01, -3.4869e+00, 3.0524e+00, 0.0, 0.0, 0.0),
    9: (0.0, 3.679e-01, -2.1401e+00, 4.1227e+00, -4.1439e+00, 1.9218e+00, -2.3612e-01, -4.3424e-02, 0.0, 0.0),
    10: (0.0, 2.4678e-01, -2.0728e+00, 5.328e+00, -1.1281e+01, 1.9116e+01, -2.1885e+01, 1.516e+01, -5.6643e+00, 8.6438e-01),
    11: (0.0, 9.915e-02, -3.0619e-01, 4.0033e-01, -5.8771e-01, 7.9896e-01, -5.8314e-01, 2.0296e-01, -2.7052e-02, 0.0),
    12: (0.0, -2.8282e-01, 5.3922e-02, -2.7069e-01, 6.395e-01, -6.5631e-01, 3.6878e-01, -1.1772e-01, 2.0072e-02, -1.4232e-03),
    13: (-0.4558, -2.8394e-01, 7.055e-02, 2.6421e-02, -3.0037e-02, 1.1307e-02, -2.1956e-03, 2.1715e-04, -8.4857e-06, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
