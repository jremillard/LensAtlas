# Miniature camera lens, 7 elements, 6.377 mm, f/1.89

- lens: US12242034B2/table-7
- source: US12242034B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.377
- f_number: 1.89
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens
system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.377 mm at f/1.89, with a
half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1.89 (focal length divided by entrance pupil diameter).
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.343 | 0.93 | 1.546 / 55.990 | element 1, asphere |
| 2 | 14.429 | 0.05 | air | asphere |
| 3 | 18.505 | 0.27 | 1.668 / 20.377 | element 2, asphere |
| 4 | 5.881 | 0.345 | air | asphere |
| 5 | -26.182 | 0.368 | 1.571 / 37.403 | element 3, asphere |
| 6 | -11.911 | 0.209 | air | asphere |
| 7 | -18.781 | 0.313 | 1.668 / 20.377 | element 4, asphere |
| 8 | -284.555 | 0.436 | air | asphere |
| 9 | 11.914 | 0.4 | 1.641 / 23.959 | element 5, asphere |
| 10 | 10.037 | 0.706 | air | asphere |
| 11 | 3.126 | 0.563 | 1.546 / 55.990 | element 6, asphere |
| 12 | 7.066 | 1.069 | air | asphere |
| 13 | 72.524 | 0.5 | 1.537 / 55.735 | element 7, asphere |
| 14 | 2.816 | 0.18 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.197 | filter or cover glass |
| 16 | infinity | 0.709 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.730453 | -2.4681E-02 | 2.22203E-01 | -9.24682E-01 | 2.45273E+00 | -4.371894E+00 | 5.438958E+00 | -4.837853E+00 | 3.115729E+00 | -1.455622E+00 | 4.88386E-01 | -1.14664E-01 | 1.788E-02 | -1.663E-03 | 7E-05 |
| 2 | -37.257466 | -6.016E-03 | -1.0423E-02 | 8.7004E-02 | -2.77242E-01 | 5.41956E-01 | -6.89466E-01 | 5.74884E-01 | -3.02034E-01 | 8.3438E-02 | 2.103E-03 | -1.0641E-02 | 3.822E-03 | -6.22E-04 | 4.1E-05 |
| 3 | 98.058633 | -9.69E-03 | 2.9719E-02 | -1.07517E-01 | 3.22688E-01 | -6.94534E-01 | 1.093565E+00 | -1.280723E+00 | 1.121795E+00 | -7.30151E-01 | 3.46685E-01 | -1.16149E-01 | 2.5917E-02 | -3.446E-03 | 2.06E-04 |
| 4 | 4.915452 | 2.629E-03 | 3.9315E-02 | -7.2217E-01 | 4.94565E+00 | -1.9091424E+01 | 4.7109812E+01 | -7.8870039E+01 | 9.2348805E+01 | -7.6526682E+01 | 4.4705185E+01 | -1.8010696E+01 | 4.762747E+00 | -7.4394E-01 | 5.2007E-02 |
| 5 | -86.543335 | 3.11E-02 | -3.92679E-01 | 2.247206E+00 | -8.069424E+00 | 1.9150603E+01 | -3.1083703E+01 | 3.5074132E+01 | -2.749001E+01 | 1.4640906E+01 | -4.987135E+00 | 9.09981E-01 | -1.6949E-02 | -2.3955E-02 | 3.042E-03 |
| 6 | 67.455905 | -6.8652E-02 | 7.50562E-01 | -4.599034E+00 | 1.7694195E+01 | -4.5496197E+01 | 8.11519E+01 | -1.0272395E+02 | 9.334499E+01 | -6.0946523E+01 | 2.8283635E+01 | -9.084295E+00 | 1.915777E+00 | -2.382E-01 | 1.3212E-02 |
| 7 | 0 | -6.3597E-02 | 2.0887E-01 | -6.85419E-01 | 6.70067E-01 | 3.066041E+00 | -1.4545976E+01 | 3.1533567E+01 | -4.2938766E+01 | 3.959487E+01 | -2.5194532E+01 | 1.0932924E+01 | -3.095598E+00 | 5.16262E-01 | -3.8503E-02 |
| 8 | -99 | -5.0984E-02 | 3.393E-03 | 3.30471E-01 | -1.769358E+00 | 4.964138E+00 | -8.965838E+00 | 1.1136061E+01 | -9.788972E+00 | 6.149233E+00 | -2.745085E+00 | 8.50943E-01 | -1.74208E-01 | 2.1189E-02 | -1.16E-03 |
| 9 | 0 | -9.042E-02 | 9.2737E-02 | -1.42707E-01 | 2.23835E-01 | -2.88742E-01 | 2.75427E-01 | -1.93699E-01 | 1.02589E-01 | -4.1834E-02 | 1.3209E-02 | -3.142E-03 | 5.24E-04 | -5.4E-05 | 2E-06 |
| 10 | 0 | -9.865E-02 | 7.7205E-02 | -7.1604E-02 | 7.0233E-02 | -6.2324E-02 | 4.3898E-02 | -2.3267E-02 | 9.089E-03 | -2.581E-03 | 5.23E-04 | -7.4E-05 | 7E-06 | 0 | 0 |
| 11 | -8.879353 | 1.58E-03 | -1.1699E-02 | 1.1472E-02 | -8.23E-03 | 3.914E-03 | -1.315E-03 | 3.16E-04 | -5.4E-05 | 7E-06 | -1E-06 | 0 | 0 | 0 | 0 |
| 12 | -1.003142 | 3.554E-03 | -8.227E-03 | 7.337E-03 | -4.08E-03 | 1.41E-03 | -3.33E-04 | 5.7E-05 | -7E-06 | 1E-06 | 0 | 0 | 0 | 0 | 0 |
| 13 | 24.944796 | -9.9016E-02 | 4.1584E-02 | -1.2379E-02 | 3.302E-03 | -7.07E-04 | 1.11E-04 | -1.2E-05 | 1E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -3.558268 | -9.5078E-02 | 4.5635E-02 | -1.7156E-02 | 4.945E-03 | -1.056E-03 | 1.65E-04 | -1.9E-05 | 2E-06 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.377 | mm | 0.0255 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 7 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- The text only says that the stop is between the second and the third lens, as an example. Surface
  5 is our choice.
- The patent prints the high aspheric terms with few digits. Changing them within their last digit
  moves the rays of the outer field by more than 0.1 mm, so the blur there says nothing about the
  lens.
