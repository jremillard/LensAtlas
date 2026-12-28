"""US11249280B2/example-1: miniature camera lens, 7 elements, 3.661 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.661 / 1.99
HALF_FIELD = 41.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.32177197, 0.4999327, (1.546, 56.114)),  # 1
    (4.3592239, 0.02, None),
    (3.55744846, 0.15, (1.669, 20.353)),
    (2.1807528, 0.1605408, None),  # 4: stop
    (3.19075254, 0.2250968, (1.546, 56.114)),  # 5
    (5.25704546, 0.2445247, None),
    (-19.346514, 0.2574985, (1.546, 56.114)),
    (-13.901939, 0.2232606, None),
    (-3.9144784, 0.23, (1.658, 21.494)),
    (-6.9464618, 0.1659446, None),  # 10
    (3.13913191, 0.3975189, (1.658, 21.494)),
    (3.32803006, 0.2000373, None),
    (1.6130931, 0.4732949, (1.537, 55.711)),
    (1.25423638, 0.1960642, None),
    (0.0, 0.11, (1.519, 64.197)),  # 15
    (0.0, 0.6462859, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.04225, -1.109e-02, 6.5395e-02, -3.5585e-01, 8.37547e-01, -1.16959e+00, 7.69682e-01, -2.201e-01, 0.0),
    2: (-13.0186, -1.2757e-01, 1.62643e-01, 4.6709e-02, -9.0497e-01, 1.810264e+00, -1.59507e+00, 5.19188e-01, 0.0),
    3: (-3.30037, -1.4907e-01, 3.16326e-01, -2.9274e-01, 2.62465e-01, -2.6122e-01, 5.40505e-01, -3.951e-01, 0.0),
    4: (0.183035, -5.422e-02, 1.24861e-01, -9.712e-02, 6.97622e-01, -2.45971e+00, 4.285749e+00, -2.46262e+00, 0.0),
    5: (3.251627, -1.0203e-01, 1.16345e-01, -9.2073e-01, 3.503033e+00, -7.16227e+00, 8.464664e+00, -3.75066e+00, 0.0),
    6: (0.084295, -7.246e-02, -4.296e-02, 2.96282e-01, -1.61655e+00, 5.020739e+00, -6.77596e+00, 3.949973e+00, 0.0),
    7: (0.0000000552, -1.6181e-01, -4.673e-02, -2.324e-01, 3.20309e-01, 2.284e-01, -3.8514e-01, 1.18117e-01, 0.0),
    8: (-0.00000008, -1.3136e-01, 4.9038e-02, -5.3293e-01, 8.55096e-01, -4.8645e-01, 1.12965e-01, -8.35e-03, 0.0),
    9: (-0.32032, -1.2533e-01, 3.87571e-01, -1.14051e+00, 1.245353e+00, -4.7325e-01, -8.635e-02, 6.2731e-02, 0.0),
    10: (12.05073, -1.8017e-01, 2.4682e-01, -4.4573e-01, 4.8776e-01, -2.6026e-01, 6.4589e-02, -6.03e-03, 0.0),
    11: (-50.0, 1.43409e-01, -6.0684e-01, 8.05038e-01, -6.7425e-01, 3.26394e-01, -8.106e-02, 8.02e-03, 0.0),
    12: (-34.5841, 5.2766e-02, -2.8218e-01, 3.13255e-01, -2.0774e-01, 8.0602e-02, -1.662e-02, 1.402e-03, 0.0),
    13: (-0.9471, -5.1052e-01, 2.11099e-01, -9.41e-03, -2.225e-02, 8.874e-03, -1.59e-03, 1.43e-04, -5.2e-06),
    14: (-1.00164, -4.435e-01, 2.8223e-01, -1.4378e-01, 5.3977e-02, -1.358e-02, 2.101e-03, -1.8e-04, 6.33e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
