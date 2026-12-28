"""US12158562B2/example-3: miniature camera lens, 7 elements, 6.68 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.68 / 1.88
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.8436, 0.6266, (1.535, 55.69)),  # 1
    (4.98, 0.1633, None),
    (0.0, 0.0095, None),  # 3: stop
    (4.9798, 0.6368, (1.535, 55.69)),
    (-53.7742, 0.03, None),  # 5
    (18.798, 0.2822, (1.661, 20.37)),
    (5.2767, 0.5531, None),
    (-842.3562, 0.4054, (1.535, 55.69)),
    (-18.0036, 0.5514, None),
    (-9.3516, 0.4005, (1.661, 20.37)),  # 10
    (17.8525, 0.1891, None),
    (3.0402, 1.0986, (1.614, 25.59)),
    (8.9473, 0.9476, None),
    (5.5194, 0.7724, (1.535, 55.69)),
    (2.2588, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.6232, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.181981, 5.311016e-03, -5.684157e-03, 6.085378e-03, -8.087301e-03, 5.866957e-03, -2.699864e-03, 7.590327e-04, -1.160453e-04, 7.3368e-06),
    2: (-46.24372, 2.646188e-02, -4.67348e-02, 4.01164e-02, -3.278608e-02, 2.089519e-02, -8.792286e-03, 2.274114e-03, -3.276638e-04, 2.009402e-05),
    4: (-82.35904, 6.686677e-02, -9.858077e-02, 1.043445e-01, -8.517896e-02, 5.119184e-02, -2.03378e-02, 4.972943e-03, -6.761362e-04, 3.895688e-05),
    5: (0.0, 1.633807e-02, -4.203968e-02, 4.940367e-02, -4.661219e-02, 3.553094e-02, -1.897672e-02, 6.270028e-03, -1.130497e-03, 8.461257e-05),
    6: (0.0, 9.936288e-03, -3.789077e-02, 5.35805e-02, -5.438805e-02, 4.181989e-02, -2.240303e-02, 7.590094e-03, -1.42957e-03, 1.131321e-04),
    7: (-1.813266, -1.389194e-03, 6.084297e-04, 8.01356e-04, 1.73873e-03, -2.044573e-03, 9.811067e-04, -1.576921e-04, -6.539776e-06, 2.970899e-06),
    8: (0.0, -1.667064e-02, -7.125031e-03, 1.09214e-02, -2.07633e-02, 2.16811e-02, -1.326986e-02, 4.815789e-03, -9.36759e-04, 7.429958e-05),
    9: (0.0, -1.421686e-02, 4.682657e-04, -3.559125e-03, -7.377955e-04, 2.850175e-03, -1.92522e-03, 6.819815e-04, -1.216929e-04, 8.312716e-06),
    10: (8.302593, -1.794939e-02, 1.874446e-02, -1.061819e-02, 3.008168e-03, -7.753328e-04, 2.926197e-04, -7.609271e-05, 9.663806e-06, -4.714483e-07),
    11: (0.0, -8.585888e-02, 5.267857e-02, -2.633897e-02, 9.609629e-03, -2.673123e-03, 5.529874e-04, -7.525029e-05, 5.742e-06, -1.830883e-07),
    12: (-4.441908, -4.970573e-02, 2.532889e-02, -1.300547e-02, 4.51382e-03, -1.108946e-03, 1.894948e-04, -2.123826e-05, 1.386247e-06, -3.929159e-08),
    13: (3.948781, 5.009582e-03, -4.421336e-03, 4.140924e-04, 5.466768e-05, -2.070344e-05, 2.771808e-06, -2.019787e-07, 7.930975e-09, -1.312313e-10),
    14: (-4.332387, -7.032196e-02, 2.058955e-02, -4.864503e-03, 7.741967e-04, -7.770484e-05, 4.890177e-06, -1.880791e-07, 4.053409e-09, -3.76019e-11),
    15: (-6.354717, -3.152918e-02, 7.674707e-03, -1.385477e-03, 1.560337e-04, -1.121143e-05, 5.261994e-07, -1.581094e-08, 2.774647e-10, -2.162483e-12),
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
