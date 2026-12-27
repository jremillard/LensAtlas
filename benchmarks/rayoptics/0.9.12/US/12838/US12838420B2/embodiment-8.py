"""US12838420B2/embodiment-8: three-element wide-angle lens, object at 20 mm. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

COVER = (1.517, 64.2)
GLUE = (1.485, 53.2)

ROWS = [  # radius (0 is flat), thickness, glass; surfaces 1 to 13
    (0.0, 0.1, COVER),
    (0.0, 0.01, GLUE),
    (0.0, 0.216, (1.587, 28.3)),
    (0.5467, 0.324, None),
    (0.0, 0.034, None),  # 5: stop
    (0.406, 0.28, (1.534, 56.0)),
    (-0.2071, 0.11, None),
    (-0.2626, 0.15, (1.699, 30.1)),
    (0.0, 0.01, GLUE),
    (0.0, 0.3, COVER),
    (0.0, 0.01, GLUE),
    (0.0, 0.1, COVER),
    (0.0, 0.092, None),
]

ASPHERES = {  # K, then A4 to A14
    4: (1.02072, 4.925, -3.3315e+01, 1.9174e+03, -3.0546e+04, 2.2885e+05, 0.0),
    6: (-1.07166, -2.1079, -9.5451e+02, 1.0717e+05, -5.5236e+06, 1.0093e+08, 0.0),
    7: (-0.579776, 1.5877e+01, 3.1449e+02, -3.0852e+04, 1.1898e+06, -2.508e+07, 2.0517e+08),
    8: (-1.20383, 2.0489e+01, -3.9737e+02, -1.1632e+03, 2.3135e+05, -6.1719e+06, 4.4844e+07),
}


def build(numbers, distance, epd, stop, rows=ROWS):
    """The surfaces of the table with the given numbers, the object at distance."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number in numbers:
        radius, thickness, glass = rows[number - 1]
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(range(1, 14), 20.0, 0.55 / 4.7, stop=5))}
for element, (front, back) in enumerate(((3, 4), (6, 7), (8, 9)), start=1):
    # The element alone in air: no cement behind its back surface.
    alone = list(ROWS)
    alone[back - 1] = (ROWS[back - 1][0], ROWS[back - 1][1], None)
    out[f"f_element{element}"] = focal_length(build((front, back), 1e10, 0.01, stop=front, rows=alone))
print(json.dumps(out))
