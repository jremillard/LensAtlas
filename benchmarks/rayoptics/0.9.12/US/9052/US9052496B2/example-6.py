"""US9052496B2/example-6: 13-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d5, d11, d19, d23
    (12.253, 3.9, 42.25, 0.5, 30.131, 1.852, 1.792),
    (34.01, 5.5, 17.65, 18.216, 15.295, 3.902, 17.765),
    (146.736, 6.2, 4.2, 50.139, 1.2, 7.988, 21.173),
]

ASPHERES = {  # K, A4 to A12
    8: (0.0, -3.5858e-05, 2.4861e-07, 4.94e-09, -3.3927e-11, 0.0),
    9: (0.0, -4.134e-05, 2.559e-07, 4.4168e-09, -3.1422e-11, 0.0),
    13: (0.0, -5.2983e-05, 2.0253e-07, -1.2792e-08, 2.8958e-10, -4.25e-12),
    14: (0.0, -6.2854e-05, 8.4558e-07, -1.8324e-08, 2.5748e-10, -3.5919e-12),
    18: (0.0, -2.1016e-04, 2.4063e-06, -4.7736e-08, 2.1412e-10, 0.0),
    19: (0.0, 1.3521e-04, 2.7443e-06, -4.1225e-08, 4.3064e-10, 0.0),
    22: (0.0, -9.6701e-05, -6.1207e-06, -1.9986e-08, -8.1834e-10, 0.0),
    23: (0.0, -9.4077e-05, -5.7209e-06, 2.0088e-08, -6.4909e-10, 0.0),
    24: (0.0, -8.6723e-05, 3.9573e-07, 1.7241e-10, -4.8654e-12, 0.0),
    25: (0.0, -6.4671e-05, 2.1758e-07, 1.5033e-09, -7.8307e-12, 0.0),
}


def rows(d5, d11, d19, d23):
    """Radius (0 is flat), thickness, glass."""
    return [
        (53.869, 1.4, (2.001, 29.13)),
        (41.489, 6.5, (1.497, 81.61)),
        (385.67, 0.1, None),
        (55.99, 3.651, (1.497, 81.61)),
        (183.826, d5, None),
        (133.074, 1.2, (1.883, 40.76)),
        (13.0, 6.752, None),
        (-22.448, 1.1, (1.72903, 54.04)),
        (78.775, 0.3, None),
        (50.097, 2.524, (1.94595, 17.98)),
        (-118.907, d11, None),
        (0.0, 1.0, None),  # 12, stop
        (10.006, 3.182, (1.497, 81.54)),
        (50.035, 3.296, None),
        (21.0, 5.711, (1.651, 56.16)),
        (-8.556, 0.8, (1.883, 40.76)),
        (19.506, 0.2, None),
        (10.218, 2.8, (1.58313, 59.38)),
        (-47.461, d19, None),
        (50.425, 1.0, (1.6968, 55.53)),
        (10.296, 2.136, None),
        (-43.475, 1.2, (1.53071, 55.69)),
        (-98.704, d23, None),
        (-236.932, 4.726, (1.4971, 81.56)),
        (-18.026, 14.729, None),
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
        if number == 12:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{position}"] = fod.efl
    out[f"bf_{position}"] = fod.bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        try:
            ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
            out["ih_1"] = abs(float(ray[-1][0][1]))
        except TraceError:  # the chief ray is lost
            out["ih_1"] = float("nan")
print(json.dumps(out))
