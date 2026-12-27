"""LensLibrary/Yang2016b: fisheye zoom lens of 180 deg at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
STOP = 10
POSITIONS = {1: (26.604, 38.0), 2: (12.58, 45.602), 3: (4.072, 53.762)}  # d7, d17
ASPHERE = [0.0, -1.74172e-06, 6.94079e-09, -6.54051e-11, 2.04548e-13, -3.48448e-16]  # from r^2
CONIC = -0.245355  # of surface 2


def build(d7, d17):
    rows = [  # radius (0 is flat), thickness, (index, Abbe number)
        (108.248, 2.238, (1.6779, 55.2)),
        (15.908, 22.694, None),
        (-41.131, 2.0, (1.618, 63.4)),
        (23.403, 5.818, (1.78472, 25.7)),
        (137.397, 5.921, None),
        (-20.462, 2.685, (1.5168, 64.2)),
        (-25.48, d7, None),
        (29.267, 2.0, (1.50847, 61.2)),
        (631.432, 12.375, None),
        (0.0, 0.179, None),  # stop
        (25.937, 5.232, (1.49782, 67.0)),
        (-16.698, 1.0, (1.883, 40.8)),
        (25.856, 7.861, (1.60342, 38.0)),
        (-28.408, 0.0, None),
        (149.053, 1.305, (1.80518, 25.4)),
        (37.205, 3.805, (1.618, 63.4)),
        (-39.784, d17, None),
    ]
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 2:
            sm.ifcs[i].profile = EvenPolynomial(r=radius, cc=CONIC, coefs=ASPHERE)
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, spaces in POSITIONS.items():
    data = build(*spaces)["analysis_results"]["parax_data"].fod
    out[f"f_{position}"], out[f"bf_{position}"] = float(data.efl), float(data.bfl)
    if position == 1:
        out["zemax_f"], out["zemax_bf"] = float(abs(data.efl)), float(data.bfl)
print(json.dumps(out))
