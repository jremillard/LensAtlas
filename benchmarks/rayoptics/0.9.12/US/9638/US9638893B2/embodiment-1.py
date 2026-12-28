"""US9638893B2/embodiment-1: three-element lens, object at 600 mm. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A16; surfaces 1 to 9
    (0.848804821, 0.513, (1.535, 56.07), 0.122106, -6.4332e-04, -2.58026e-02, 1.00186, -4.23805, 9.91922, -1.17917e+01, 8.8741),
    (2.205401548, 0.143, None, 14.5448, -9.87186e-02, 2.63247, -5.88099e+01, 5.75648e+02, -3.00096e+03, 7.91934e+03, -8.51578e+03),
    (0.0, 0.263, None),  # 3: stop
    (-1.208297825, 0.336, (1.643, 22.47), 0.853809, -7.81909e-01, -8.49939e-01, 3.03407e+01, -3.11976e+02, 1.45641e+03, -2.89774e+03, 1.35594e+03),
    (-2.08494476, 0.214, None, 0.448992, -1.6931, 5.85139, -1.67037e+01, 2.77661e+01, -5.4662, -2.59816e+01, 1.43091e+01),
    (1.177958479, 0.57, (1.544, 56.09), -14.4104, -7.9092e-01, 4.9829e-01, 2.9354e-01, -3.15288e-01, -9.6693e-02, 1.67006e-01, -4.43712e-02),
    (1.410696843, 0.114, None, -3.6109, -5.19895e-01, 4.24519e-01, -3.12444e-01, 1.42703e-01, -2.76209e-02, -3.11872e-03, 1.34499e-03),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.55, None),
]  # fmt: skip


def focal_length(rows, distance, epd, stop, angle=1.0):
    """Stop is the position in rows, counted from 1."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(ROWS, 600.0, 2.42952 / 2.02, stop=3, angle=35.87)}
for element, first in enumerate((0, 3, 5), start=1):  # position in ROWS
    out[f"f_element{element}"] = focal_length(ROWS[first : first + 2], 1e10, 0.1, stop=1)
print(json.dumps(out))
