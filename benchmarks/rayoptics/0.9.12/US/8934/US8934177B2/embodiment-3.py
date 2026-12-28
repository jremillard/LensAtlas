"""US8934177B2/embodiment-3: fourteen-element zoom lens at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
STOP = 13
POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3498, 4.12039, 13.293, 1.314, 26.7846, 2.6023, 24.263, 1.5, 15.04967),
    2: (88.7103, 4.94458, 6.8442, 14.9096, 13.189, 6.1759, 17.7843, 4.4051, 15.049166),
    3: (169.7501, 5.7685, 3.5698, 27.0551, 1.0435, 2.6, 16.9458, 8.8195, 15.047525),
}
ASPHERES = {  # K, A4 to A10
    11: (0.0, -1.53017e-05, -2.77884e-08, -4.66255e-10, -1.11845e-11),
    12: (0.0, 4.36828e-06, 5.32333e-08, -2.5416e-09, 1.79282e-12),
    17: (0.0, -2.1599e-05, 1.15735e-07, -4.20116e-09, 3.761e-11),
}


def rows(d5, d10, d19, d21, d23, d25):
    """Surface: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.3586, 4.1439, (1.48749, 70.4)),
        (-293.249, 0.15, None),
        (36.9023, 1.0, (1.85026, 32.3)),
        (24.73, 5.0, (1.497, 81.6)),
        (116.9458, d5, None),
        (299.485, 0.8, (1.8061, 33.3)),
        (13.1567, 2.5244, (1.94595, 18.0)),
        (24.7543, 1.7804, None),
        (-40.0373, 0.7, (1.8042, 46.5)),
        (95.3652, d10, None),
        (18.214, 4.9477, (1.73077, 40.5)),
        (-254.8119, 1.7496, None),
        (0.0, 1.5, None),
        (52.1315, 0.8, (1.90366, 31.3)),
        (12.5104, 3.6922, (1.48749, 70.4)),
        (41.6489, 1.6, None),
        (22.312, 4.853, (1.58913, 61.3)),
        (-21.7936, 0.7, (1.76182, 26.6)),
        (-34.451, d19, None),
        (41.835, 0.7, (1.7725, 49.6)),
        (15.8118, d21, None),
        (-27.3141, 0.8, (1.8042, 46.5)),
        (95.6058, d23, None),
        (51.1383, 4.0438, (1.84666, 23.8)),
        (-54.8638, d25, None),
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
