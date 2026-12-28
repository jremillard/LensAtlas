"""US8576493B2/embodiment-2: six-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d4, d6, d13
    (17.033, 5.23582, 35.8414, 5.3449, 18.071, 28.112467),
    (23.4947, 6.02823, 25.9297, 6.0298, 9.4848, 34.361808),
    (32.6451, 7.26223, 18.7032, 5.6617, 3.1421, 43.209784),
]

ASPHERES = {  # K, A4, A6, A8, A10
    4: (0.0, 4.88473e-07, -1.09035e-07, 2.7708e-10, 2.39827e-13),
    6: (0.0, -3.736e-05, 1.02232e-06, -1.79321e-08, 1.26774e-10),
    8: (0.0, 9.13067e-05, 8.1933e-06, -1.76444e-08, 2.56729e-08),
    9: (0.0, 3.11191e-04, 8.11953e-06, 1.53909e-07, 3.19097e-08),
}


def rows(d4, d6, d13):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 13."""
    return [
        (145.0, 1.2, (1.72342, 38.0)),
        (15.6312, 8.5899, None),
        (49.7727, 3.6009, (1.6074, 27.0)),
        (-34.7329, d4, None),
        (-24.8576, 1.0, (1.5436, 56.0)),
        (65.5445, d6, None),
        (0.0, 1.2, None),  # 7, stop
        (9.5724, 2.4259, (1.58913, 61.3)),
        (-36.9841, 2.5738, None),
        (-80.2626, 1.0, (1.69895, 30.0)),
        (10.8474, 4.2438, None),
        (42.4175, 1.9813, (1.58913, 61.3)),
        (-31.1207, d13, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 7:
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


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{i}"] = fod.efl
    out[f"bf_{i}"] = fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{i}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
