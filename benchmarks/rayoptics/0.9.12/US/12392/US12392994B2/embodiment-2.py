"""US12392994B2/embodiment-2: miniature camera lens, 7 elements, 5.595 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.595 / 2
HALF_FIELD = 38.93

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.212, None),  # 1: stop
    (3.704, 0.635, (1.5444, 55.82)),
    (13.238, 0.098, None),
    (4.948, 0.819, (1.67, 19.39)),
    (3.028, 0.317, None),  # 5
    (5.903, 0.542, (1.5444, 55.82)),
    (-33.61, 0.106, None),
    (-29.921, 0.512, (1.5444, 55.82)),
    (-51.819, 0.425, None),
    (8.031, 0.38, (1.5661, 37.71)),  # 10
    (8.008, 0.469, None),
    (2.028, 0.729, (1.5444, 55.82)),
    (2.785, 0.945, None),
    (27.46, 0.42, (1.5444, 55.82)),
    (3.164, 0.444, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53259, -7.5453e-03, 1.2806e-02, -4.0293e-02, 7.0545e-02, -7.6755e-02, 5.2394e-02, -2.1839e-02, 5.075e-03, -5.0392e-04),
    3: (-30.0, -6.7119e-02, 5.3335e-02, -1.2201e-02, -3.3424e-02, 5.4061e-02, -4.238e-02, 1.9171e-02, -4.7662e-03, 5.0452e-04),
    4: (-13.188, -5.6836e-02, 6.0685e-02, -6.0185e-02, 7.3006e-02, -7.6333e-02, 5.3727e-02, -2.3285e-02, 5.6022e-03, -5.7249e-04),
    5: (-1.7773, -1.8018e-02, -2.914e-03, 1.9805e-02, -1.7482e-02, -1.6279e-03, 1.3252e-02, -1.0104e-02, 3.293e-03, -4.0781e-04),
    6: (14.404, -2.2014e-02, 6.0201e-03, -3.5316e-02, 3.8148e-02, -1.9834e-02, -2.9276e-03, 8.6458e-03, -4.0956e-03, 6.6484e-04),
    7: (-30.0, 1.2784e-02, -3.6559e-02, 1.1571e-02, 2.2735e-02, -5.4642e-02, 4.9113e-02, -2.255e-02, 5.2793e-03, -4.9604e-04),
    8: (30.0, 3.1696e-02, -1.0585e-01, 1.459e-01, -1.3235e-01, 7.1309e-02, -2.1635e-02, 3.5201e-03, -2.6414e-04, 5.1363e-06),
    9: (-29.951, 2.6071e-02, -1.1238e-01, 1.3451e-01, -1.0211e-01, 4.9259e-02, -1.4907e-02, 2.7255e-03, -2.7268e-04, 1.1373e-05),
    10: (10.932, 5.0475e-02, -1.086e-01, 9.8517e-02, -5.4615e-02, 1.9131e-02, -4.4864e-03, 7.0019e-04, -6.6117e-05, 2.863e-06),
    11: (7.261, -1.6232e-02, -3.9758e-02, 4.4071e-02, -1.9698e-02, 3.9961e-03, -2.0193e-04, -5.6823e-05, 9.7768e-06, -4.67e-07),
    12: (-3.0694, -4.2443e-02, 5.3442e-03, -2.1269e-03, 1.0728e-03, -4.1743e-04, 9.4769e-05, -1.1523e-05, 7.0533e-07, -1.7196e-08),
    13: (-6.6785, -5.2506e-05, -3.0105e-03, 1.0556e-03, -2.7206e-04, 4.716e-05, -5.3725e-06, 3.8631e-07, -1.5917e-08, 2.8811e-10),
    14: (-12.909, -1.0492e-01, 4.6129e-02, -9.9956e-03, 1.3233e-03, -1.1408e-04, 6.4639e-06, -2.3291e-07, 4.8431e-09, -4.4201e-11),
    15: (-12.253, -4.9812e-02, 1.6983e-02, -3.4744e-03, 4.5521e-04, -3.8713e-05, 2.1272e-06, -7.2766e-08, 1.4019e-09, -1.1527e-11),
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
