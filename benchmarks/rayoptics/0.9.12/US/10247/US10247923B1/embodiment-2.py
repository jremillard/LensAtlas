"""US10247923B1/embodiment-2: miniature camera lens, 6 elements, 3.773 mm, f/2.15. RayOptics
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
STOP = 1
EPD = 3.773 / 2.15
HALF_FIELD = 38.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.292, 0.23, (1.5352, 56.09)),
    (1.437, 0.06, None),
    (1.044, 0.3, (1.5352, 56.09)),
    (2.036, 0.283, None),  # 5
    (2.637, 0.23, (1.8467, 23.78)),
    (1.731, 0.134, None),
    (6.261, 0.672, (1.5352, 56.09)),
    (-1.909, 0.745, None),
    (-1.688, 0.405, (1.8467, 23.78)),  # 10
    (-3.131, 0.066, None),
    (1.254, 0.882, (1.5352, 56.09)),
    (1.192, 0.484, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8925, -3.6534e-02, 8.5815e-02, 1.6216e-02, 1.9196e-02, -1.9803e-01, 3.1744e-01, -1.2189e-01),
    3: (-7.4542, -2.4467e-01, 2.5438e-01, 1.8316e-01, -3.6678e-01, 4.3985e-02, 2.494e-01, -1.0181e-02),
    4: (0.0, -4.4742e-01, 2.0567e-01, -1.5627e-01, -1.5497e-01, 6.646e-02, 1.5469e-01, -1.5082e-01),
    5: (1.511, 5.9764e-02, -2.8723e-01, 1.0805e-01, 1.0609e-02, -2.7067e-02, -5.2583e-02, 1.7447e-02),
    6: (-1.47, -2.4309e-01, 1.1308e-01, -1.035e-02, -1.7853e-03, 1.6049e-03, -3.9593e-04, -6.6172e-03),
    7: (-0.65693, -2.8445e-01, 1.8103e-01, -5.802e-02, 6.1764e-03, -5.5109e-04, 3.5843e-03, -2.1038e-03),
    8: (-17.612, -3.3467e-02, -1.6635e-02, 4.5386e-02, -1.1822e-02, -5.7852e-03, 2.9011e-03, 1.7677e-04),
    9: (-0.55847, -1.3987e-02, -2.3733e-02, 2.0788e-02, -1.7254e-04, -2.673e-03, 8.1727e-04, 2.2186e-03),
    10: (-18.819, -2.9845e-02, 1.0872e-02, 9.5886e-04, -9.737e-05, -6.3687e-06, 0.0, 0.0),
    11: (0.0, 1.5563e-02, 3.1342e-03, 5.4411e-04, 1.1238e-04, 1.6289e-05, 0.0, 0.0),
    12: (-8.3713, -1.1903e-01, 2.2161e-02, -1.6111e-03, -5.053e-05, -6.1098e-05, 9.6611e-06, 4.9209e-06),
    13: (-3.7608, -6.0263e-02, 1.5044e-02, -2.3419e-03, 9.4611e-05, 1.7808e-05, -2.2828e-06, 6.4885e-08),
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
