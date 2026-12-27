"""US12800891B2/table-7: 21-element telephoto lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 16.5054

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (155.3859, 1.5, (1.8061, 33.27)),
    (87.9098, 7.0, (1.437, 95.1)),
    (-19712.1002, 0.2, None),
    (88.8134, 6.6136, (1.497, 81.61)),
    (1742.4292, 2.9924, None),
    (80.2347, 3.8385, (1.8061, 33.27)),
    (-299.2285, 0.2, None),
    (-1602.0549, 1.1, (1.7725, 49.6)),
    (31.8602, 4.7478, None),
    (-244.3384, 1.0, (1.618, 63.39)),
    (100.035, 0.2, None),
    (46.2756, 3.3797, (1.84666, 23.78)),
    (150.3166, 7.329, None),
    (-44.2237, 0.9, (1.8707, 40.73)),
    (-211.5283, 27.6167, None),
    (0.0, 1.0, None),  # 16, stop
    (39.6505, 4.5135, (1.72916, 54.67)),
    (129.0097, 0.2, None),
    (33.518, 4.8373, (1.497, 81.61)),
    (104.6825, 1.2695, None),
    (40.328, 1.2, (1.8707, 40.73)),
    (17.7268, 10.8384, (1.618, 63.39)),
    (-52.1009, 1.2, (1.92119, 23.96)),
    (70.7502, 4.3238, None),
    (-107.9119, 3.0681, (1.91082, 35.25)),
    (-34.5861, 0.8, (1.6968, 55.46)),
    (71.1489, 0.5, None),
    (30.8183, 4.8708, (1.85108, 40.12)),
    (-108.9359, 3.2329, None),
    (371.2133, 3.2535, (1.92286, 20.88)),
    (-37.0546, 0.8, (1.834, 37.34)),
    (26.9939, 12.4026, None),
    (49.3332, 5.2127, (1.61772, 49.81)),
    (-70.0042, 3.2154, None),
    (0.0, 1.6, (1.58313, 59.38)),
    (65.2278, 6.6156, None),
    (-24.1077, 1.3, (1.92286, 20.88)),
    (-34.8422, 23.628, None),
    (0.0, 2.5, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # K, A4, A6, A8, A10
    28: (0.5351, -9.88774e-06, -2.81003e-09, 7.79768e-12, -4.31679e-14),
    29: (0.0, 5.3193e-06, -2.83356e-09, 1.59763e-11, -4.15133e-14),
    35: (0.0, 1.81838e-05, -4.20016e-08, 2.38986e-10, -1.92096e-13),
    36: (0.0, 1.39207e-05, -3.93743e-08, 1.9198e-10, 4.2623e-14),
}

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=72.0441 / 2.91)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 16:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}))
