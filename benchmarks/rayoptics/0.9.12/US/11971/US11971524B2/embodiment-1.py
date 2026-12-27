"""US11971524B2/embodiment-1: miniature camera lens, 7 elements, 5.445 mm, f/1.85. RayOptics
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
EPD = 5.445 / 1.85
HALF_FIELD = 42.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.669, None),  # 1: stop
    (1.908, 0.785, (1.4959, 81.65)),
    (6.029, 0.27, None),
    (9.131, 0.248, (1.67, 19.39)),
    (5.731, 0.307, None),  # 5
    (-90.443, 0.27, (1.6153, 25.94)),
    (-193.038, 0.04, None),
    (9.55, 0.304, (1.5444, 55.82)),
    (9.338, 0.441, None),
    (11.466, 0.365, (1.5661, 37.71)),  # 10
    (10.367, 0.399, None),
    (2.365, 0.522, (1.5444, 55.82)),
    (5.604, 0.915, None),
    (-2.126, 0.453, (1.5346, 55.69)),
    (-119.049, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.061, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.067, 1.6435e-02, 1.8061e-02, -4.37e-02, 7.9016e-02, -8.825e-02, 6.1898e-02, -2.6493e-02, 6.332e-03, -6.5336e-04),
    3: (-85.876, 3.8115e-02, -5.8649e-02, 8.4219e-02, -1.0759e-01, 1.0238e-01, -6.6303e-02, 2.7051e-02, -6.2118e-03, 6.051e-04),
    4: (-38.598, -2.8292e-02, 2.2918e-04, 3.5948e-02, -4.5836e-02, 3.6388e-02, -1.4626e-02, 5.0062e-04, 1.7876e-03, -4.502e-04),
    5: (9.8259, -3.5184e-02, 8.3818e-02, -3.6366e-01, 1.0616e+00, -1.8083e+00, 1.8718e+00, -1.1559e+00, 3.9129e-01, -5.5671e-02),
    6: (76.7, 1.1673e-02, 5.7986e-02, -4.5942e-01, 1.2806e+00, -2.1058e+00, 2.119e+00, -1.2847e+00, 4.2974e-01, -6.065e-02),
    7: (-5.4395, 8.2832e-03, -1.6424e-02, -2.801e-02, 5.814e-02, -4.534e-02, 1.0695e-02, 4.7939e-03, -3.1073e-03, 5.0297e-04),
    8: (-25.231, -9.2062e-02, 3.6878e-02, -6.1512e-02, 9.5818e-02, -8.7512e-02, 5.7744e-02, -2.4616e-02, 5.6634e-03, -5.2708e-04),
    9: (10.52, -9.6399e-02, 6.8291e-02, -1.2802e-01, 1.6467e-01, -1.3598e-01, 7.3116e-02, -2.3572e-02, 4.0564e-03, -2.8523e-04),
    10: (11.281, -7.9137e-02, 1.0482e-01, -1.3711e-01, 1.2334e-01, -8.1832e-02, 3.6498e-02, -1.0195e-02, 1.6096e-03, -1.0888e-04),
    11: (-35.294, -1.2503e-01, 1.0893e-01, -7.7253e-02, 4.1319e-02, -1.7527e-02, 5.2559e-03, -9.6873e-04, 9.6131e-05, -3.9087e-06),
    12: (-1.9961, -4.9115e-02, -1.5048e-03, 2.3036e-04, 3.7737e-04, -3.2962e-04, 1.1709e-04, -1.9209e-05, 1.4813e-06, -4.3777e-08),
    13: (-6.1583, 3.5049e-02, -4.7309e-02, 2.0648e-02, -6.1006e-03, 1.2452e-03, -1.6673e-04, 1.3804e-05, -6.404e-07, 1.2794e-08),
    14: (-4.3271, -4.0098e-02, 9.8409e-03, -1.7308e-04, -2.4156e-04, 4.3669e-05, -3.7792e-06, 1.853e-07, -4.9751e-09, 5.7082e-11),
    15: (-119.03, -2.425e-02, 1.8801e-03, 1.0293e-03, -3.4275e-04, 4.8697e-05, -3.9296e-06, 1.8738e-07, -4.9081e-09, 5.406e-11),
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
