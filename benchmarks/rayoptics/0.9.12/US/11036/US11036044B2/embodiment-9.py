"""US11036044B2/embodiment-9: 14-element f/1.38 lens at three focus positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
STOP = 12
POSITIONS = {  # focal length, F-number, half field, d21, d24, d26
    1: (32.49, 1.38, 33.66, 7.71, 4.52, 10.02),
    2: (32.31, 1.37, 33.81, 5.41, 6.82, 9.9),
    3: (32.67, 1.38, 33.52, 9.96, 2.27, 10.11),
}
ASPHERES = {15: (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14)}  # K, A4 to A10


def rows(d21, d24, d26):
    """Surface: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (320.116, 2.8, (1.51633, 64.1)),
        (41.977, 5.78, None),
        (174.176, 2.3, (1.51823, 58.9)),
        (39.095, 14.53, None),
        (83.274, 4.44, (1.7725, 49.6)),
        (-395.333, 6.26, None),
        (57.067, 5.14, (1.7725, 49.6)),
        (-200.681, 8.71, None),
        (607.365, 6.47, (1.7725, 49.6)),
        (-28.883, 1.5, (1.65412, 39.7)),
        (57.419, 4.23, None),
        (0.0, 7.82, None),
        (-19.812, 1.6, (1.80518, 25.4)),
        (162.417, 4.9, (1.83481, 42.7)),
        (-75.797, 0.2, None),
        (-470.465, 6.6, (1.7725, 49.6)),
        (-32.806, 0.2, None),
        (-154.187, 6.32, (1.7725, 49.6)),
        (-34.95, 3.3, None),
        (47.718, 3.77, (1.84666, 23.8)),
        (50.234, d21, None),
        (213.116, 1.5, (1.755, 52.3)),
        (42.705, 9.86, (1.497, 81.5)),
        (-106.144, d24, None),
        (-93.006, 1.5, (1.6516, 58.5)),
        (-311.395, d26, None),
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


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{name}"] = fod.efl
    out[f"bf_{name}"] = fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{name}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
